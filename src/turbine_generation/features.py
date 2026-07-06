"""
Feature engineering for the peer nowcast model, shared by the notebooks.

Single source of truth for the model spec: ``make_dataset`` returns the exact
FEATURES the model trains on.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from turbine_generation.datasets import get_reference_table, get_table
from turbine_generation.standardisation import standardise

RATED = 2300.0  # kW, shared rating -> capacity factor
BASE = 2304509  # StationId = BASE + turbine number
TRAIN_YEARS = [2020, 2021, 2022, 2023]
TEST_YEARS = [2024]
ALL_YEARS = TRAIN_YEARS + TEST_YEARS

# (turbine_names, east_metres, north_metres) as returned by turbine_geometry()
Geometry = tuple[list[str], np.ndarray, np.ndarray]


def _load_wide(years: list[int], table: str, field: str, prefix: str) -> pl.DataFrame:
    """
    Load one field across years as a wide, per-turbine panel.

    Each year is loaded (typed via ``schema``) and standardised, reduced to
    ``(TimeStamp, StationId, field)``, concatenated, de-duplicated on the keys
    (dropping the year-boundary overlap row), and pivoted so each turbine
    becomes a column ``{prefix}_T{nn}``.

    Parameters
    ----------
    years : list[int]
        Years to load and concatenate.
    table : str
        Source table name (a key in ``schema.SCHEMAS``).
    field : str
        Column to extract, e.g. ``wtc_ActPower_mean``.
    prefix : str
        Output column prefix, e.g. ``CF`` -> ``CF_T01`` ... ``CF_T21``.

    Returns
    -------
    pl.DataFrame
        Dataframe with one row per ``TimeStamp`` and one ``{prefix}_T{nn}``
        column per turbine.
    """
    frames = [
        standardise(table, get_table(y, table)).select("TimeStamp", "StationId", field)
        for y in years
    ]
    long = (
        pl.concat(frames)
        # drop the year-boundary overlap row
        .unique(subset=["TimeStamp", "StationId"], keep="first").with_columns(
            (pl.col("StationId") - BASE).alias("tn")
        )
    )
    wide = long.pivot(on="tn", index="TimeStamp", values=field)
    return wide.rename(
        {c: f"{prefix}_T{int(c):02d}" for c in wide.columns if c != "TimeStamp"}
    )


def turbine_geometry() -> Geometry:
    """
    Per-turbine east/north position (m) on a farm-centred grid, from metadata.

    Coordinates are presented in metres relative to the farm centroid.

    Returns
    -------
    Geometry
        The turbine names and the indexed aligned geometric distances for each
        turbine.
    """
    meta = get_reference_table("Hill_of_Towie_turbine_metadata").sort("Turbine Name")
    turbine_names = meta["Turbine Name"].to_list()
    lat = np.radians(meta["Latitude"].to_numpy())
    lon = np.radians(meta["Longitude"].to_numpy())
    earth_radius_m = 6_371_000.0
    east_m = earth_radius_m * (lon - lon.mean()) * np.cos(lat.mean())
    north_m = earth_radius_m * (lat - lat.mean())
    return turbine_names, east_m, north_m


def build_panel(years: list[int] | None = None) -> pl.DataFrame:
    """
    Wide 10-min panel.

    Returns df with per-turbine CF, wind speed, operational seconds, and year.
    """
    if years is None:
        years = ALL_YEARS
    else:
        assert isinstance(years, list) and isinstance(years[0], int)

    cf = _load_wide(years, "tblSCTurGrid", "wtc_ActPower_mean", "CF")
    cf = cf.with_columns(
        [(pl.col(c) / RATED).alias(c) for c in cf.columns if c != "TimeStamp"]
    )
    ws = _load_wide(years, "tblSCTurbine", "wtc_AcWindSp_mean", "WS")
    op = _load_wide(years, "tblSCTurFlag", "wtc_ScInOper_timeon", "OP")
    return (
        cf.join(ws, on="TimeStamp", how="inner")
        .join(op, on="TimeStamp", how="inner")
        .sort("TimeStamp")
        .with_columns(pl.col("TimeStamp").dt.year().alias("year"))
    )


def make_dataset(
    panel: pl.DataFrame,
    geom: Geometry,
    target: str,
    operational_only: bool = True,
) -> tuple[pl.DataFrame, pl.DataFrame, list[str], list[str]]:
    """
    Build the model-spec features for one target turbine from its neighbours.

    Parameters
    ----------
    panel : pl.DataFrame
        Wide panel from ``build_panel`` (per-turbine CF/WS/OP columns + year).
    geom : Geometry
        ``(turbine_names, east_metres, north_metres)`` from ``turbine_geometry``.
    target : str
        Target turbine name, e.g. ``"T08"``.
    operational_only : bool, default True
        Keep only rows where the target ran for >= 90% of the interval.

    Returns
    -------
    tuple[pl.DataFrame, pl.DataFrame, list[str], list[str]]
        ``(train, test, feature_names, agg_features)``; train is 2020-2023,
        test is 2024, and feature_names is the exact model inputs.
    """
    turbine_names, east_m, north_m = geom
    index_of = {name: i for i, name in enumerate(turbine_names)}
    target_idx = index_of[target]
    neighbours = [name for name in turbine_names if name != target]

    east_offset_km = {
        name: (east_m[index_of[name]] - east_m[target_idx]) / 1000.0
        for name in neighbours
    }
    north_offset_km = {
        name: (north_m[index_of[name]] - north_m[target_idx]) / 1000.0
        for name in neighbours
    }
    distance_m = {
        name: 1000.0 * float(np.hypot(east_offset_km[name], north_offset_km[name]))
        for name in neighbours
    }
    inv_distance = {name: 1.0 / distance_m[name] for name in neighbours}
    inv_distance_sum = sum(inv_distance.values())

    # channel 1 -- common exogenous factor read off the neighbours.
    distance_weighted_cf = (
        pl.sum_horizontal(
            [inv_distance[name] * pl.col(f"CF_{name}") for name in neighbours]
        )
        / inv_distance_sum
    )
    neighbour_mean_cf = pl.sum_horizontal(
        [pl.col(f"CF_{name}") for name in neighbours]
    ) / len(neighbours)
    distance_weighted_ws = (
        pl.sum_horizontal(
            [inv_distance[name] * pl.col(f"WS_{name}") for name in neighbours]
        )
        / inv_distance_sum
    )
    # channel 2 -- direct spatial i->j: lon/lat-distance x neighbour CF.
    east_cf_gradient = pl.sum_horizontal(
        [east_offset_km[name] * pl.col(f"CF_{name}") for name in neighbours]
    )
    north_cf_gradient = pl.sum_horizontal(
        [north_offset_km[name] * pl.col(f"CF_{name}") for name in neighbours]
    )

    with_features = panel.with_columns(
        distance_weighted_cf.alias("dw_cf"),
        neighbour_mean_cf.alias("mean_cf"),
        distance_weighted_ws.alias("dw_ws"),
        east_cf_gradient.alias("ew_grad"),
        north_cf_gradient.alias("ns_grad"),
        pl.col(f"CF_{target}").alias("y"),
        (pl.col(f"OP_{target}") >= 540).alias("op"),  # target ran >= 90% of interval
    )

    agg_features = ["dw_cf", "mean_cf", "dw_ws", "ew_grad", "ns_grad"]
    raw_features = [f"CF_{name}" for name in neighbours]
    raw_features += [f"WS_{name}" for name in neighbours]
    # No neighbour lag or rolling-mean features: the target CF is an AR(1) whose
    # memory is already carried by the contemporaneous neighbour cross-section,
    # so past neighbour readings add ~0 out-of-sample R2. The nowcast is kept
    # deliberately contemporaneous (see notebooks/time_lag.ipynb).
    feature_names = agg_features + raw_features

    dataset = with_features.drop_nulls(subset=["y", *feature_names])
    if operational_only:
        dataset = dataset.filter(pl.col("op"))
    train = dataset.filter(pl.col("year").is_in(TRAIN_YEARS))
    test = dataset.filter(pl.col("year").is_in(TEST_YEARS))
    return train, test, feature_names, agg_features
