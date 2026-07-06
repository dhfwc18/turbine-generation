"""Helper functions to retrieve datasets from the repository."""

from __future__ import annotations

from pathlib import Path

import polars as pl

from turbine_generation.schema import REFERENCE_SCHEMAS, SCHEMAS

REPO_ROOT: Path = Path(__file__).resolve().parents[2]
DATA_DIR: Path = REPO_ROOT / "data"
TABLES_DIR: Path = DATA_DIR / "tables"
REFERENCES_DIR: Path = DATA_DIR / "references"


def reference_file(name: str) -> Path:
    """Path to a reference CSV under ``data/references``."""
    filename = name if name.endswith(".csv") else f"{name}.csv"
    return REFERENCES_DIR / filename


def get_reference_table(name: str) -> pl.DataFrame:
    """Load a reference CSV, typed via ``REFERENCE_SCHEMAS``."""
    path = reference_file(name)
    schema = REFERENCE_SCHEMAS.get(path.name)
    if schema is None:
        msg = f"Unknown reference file {path.name!r}; not in REFERENCE_SCHEMAS"
        raise KeyError(msg)
    return pl.read_csv(path, schema_overrides=schema, encoding="utf8-lossy")


def table_files(year: int, name: str) -> list[Path]:
    """Sorted monthly CSV files for one table in one year."""
    files = sorted((TABLES_DIR / str(year)).glob(f"{name}_{year}_*.csv"))
    if not files:
        msg = f"No files for table {name!r} in {year} under {TABLES_DIR}"
        raise FileNotFoundError(msg)
    return files


def get_table(year: list[int] | int, name: str) -> pl.DataFrame:
    """Load raw table for one or more years, typed via ``SCHEMAS``."""
    if name not in SCHEMAS:
        msg = f"Unknown table {name!r}; not present in schema.SCHEMAS"
        raise KeyError(msg)
    years = [year] if isinstance(year, int) else list(year)
    if not years:
        msg = "year must be a year or a non-empty list of years"
        raise ValueError(msg)
    frames = [
        pl.read_csv(path, schema_overrides=SCHEMAS[name])
        for yr in years
        for path in table_files(yr, name)
    ]
    return pl.concat(frames, how="diagonal")
