"""Per-table standardisation for raw SCADA tables."""

from __future__ import annotations

from collections.abc import Callable, Sequence

import polars as pl

Standardiser = Callable[[pl.DataFrame], pl.DataFrame]


def _strip_strings(df: pl.DataFrame) -> pl.DataFrame:
    """Trim whitespace on string columns."""
    exprs = []
    for col, dtype in df.schema.items():
        if dtype == pl.String:
            stripped = pl.col(col).str.strip_chars()
            exprs.append(
                pl.when(stripped == "").then(None).otherwise(stripped).alias(col)
            )
    return df.with_columns(exprs) if exprs else df


def _dedup_sort(df: pl.DataFrame, keys: Sequence[str]) -> pl.DataFrame:
    """Drop duplicate rows on ``keys`` (keep first) and sort by them."""
    present = [k for k in keys if k in df.columns]
    return df.unique(subset=present, keep="first", maintain_order=True).sort(present)


def standardise_turbine_10min(df: pl.DataFrame) -> pl.DataFrame:
    """Per-turbine 10-minute tables."""
    return _dedup_sort(_strip_strings(df), ("TimeStamp", "StationId"))


def standardise_daily_summary(df: pl.DataFrame) -> pl.DataFrame:
    """Daily aggregates of the operating data."""
    return _dedup_sort(_strip_strings(df), ("TimeStamp", "StationId"))


def standardise_alarm_log(df: pl.DataFrame) -> pl.DataFrame:
    """Event log: drop exact-duplicate events."""
    return _dedup_sort(
        _strip_strings(df), ("TimeOn", "TimeOff", "StationNr", "Alarmcode")
    )


def standardise_grid_station(df: pl.DataFrame) -> pl.DataFrame:
    """Grid-monitoring-station tables."""
    return _dedup_sort(_strip_strings(df), ("TimeStamp", "Station"))


STANDARDISERS: dict[str, Standardiser] = {
    "tblSCTurGrid": standardise_turbine_10min,
    "tblSCTurbine": standardise_turbine_10min,
    "tblSCTurTemp": standardise_turbine_10min,
    "tblSCTurPress": standardise_turbine_10min,
    "tblSCTurIntern": standardise_turbine_10min,
    "tblSCTurCount": standardise_turbine_10min,
    "tblSCTurDigiIn": standardise_turbine_10min,
    "tblSCTurDigiOut": standardise_turbine_10min,
    "tblSCTurFlag": standardise_turbine_10min,
    "tblDailySummary": standardise_daily_summary,
    "tblAlarmLog": standardise_alarm_log,
    "tblGrid": standardise_grid_station,
    "tblGridScientific": standardise_grid_station,
}


def standardise(name: str, df: pl.DataFrame) -> pl.DataFrame:
    """Apply the registered standardiser to df for or return as is if none."""
    fn = STANDARDISERS.get(name)
    return fn(df) if fn is not None else df
