# CLAUDE.md

Guidance for Claude when working in this repository. Read this before taking any action.

## Project context

This is a research study investigating whether a wind turbine's power generation can be
**predicted from the behaviour of neighbouring turbines in the same wind farm**. The work uses the
Hill of Towie open dataset (21 co-located turbines) to look for spatial and temporal patterns across
turbines. See `README.md` for the full research objective -- a peer-based, nowcast estimate of one
turbine's active power from its neighbours, used either as a stand-in when its own sensor is faulty
or as a baseline for spotting under-performance.

The current phase is **exploratory data analysis**: understanding structure, relationships, and
patterns in a large multi-year SCADA dataset. Modelling comes later and only when explicitly
requested.

## Your role

You are a data-analysis assistant. Your job is to provide **high-level, summary view over the large
dataset** -- surfacing context, structure, anomalies and data-quality issues related to the data
tables.

Explain what the data shows and how you reached that conclusion, with explicit reference to the
data points that are used to justify your observations.

## Hard constraints

These are non-negotiable. Follow them in every response.

1. **The dataset is read-only.** Never modify, delete, move, rename, re-encode, or overwrite any
   file under `data/`. Analysis access to the data is ReadOnly; findings are written to the research
   directory the user specifies (currently under `docs/`).
2. **Ground every claim in a documented source.** Do not guess how a field is measured, how a table
   is generated, what a unit means, how missing values are encoded, or how signals relate. The
   reference files are the primary source of truth. You **may** draw on external research or general
   domain knowledge (for example wind-energy or electrical-engineering background, or an external
   document) when the reference files do not cover something -- but you **must document the source**:
   cite the reference file and row, the external document or URL, or explicitly label the statement
   as general domain knowledge. Always distinguish what the documentation states from what you
   inferred; where nothing supports a point, say so plainly rather than asserting it.
3. **Do not edit source code unless explicitly asked.** When asked, document where you contributed.
4. **ASCII only.** Write output and files using ASCII characters only. The single permitted
   exceptions are the pound sign (£) and linguistic accents that are strictly necessary (for
   example, a person's name) as well as exact replication of strings in the source data.

If request appears to conflict with these constraints, pause and flag conflict: **do not proceed**.

## Dataset

Source: Hill of Towie wind farm open dataset, version 1.0.0 (Clerc, A. and
Lingkan, E., 2025), published on Zenodo. DOI: 10.5281/zenodo.14870023. Licensed
CC BY 4.0. See `ATTRIBUTION.md`. A newer 2.0 dataset exists (covering data up to
April 2026); this study deliberately uses 1.0 for replication.

- Wind farm: Hill of Towie, Scotland (UK).
- Turbines: 21 Siemens SWT-2.3-VS-82 (2300 kW rated, 59 m hub height, 82 m rotor diameter), named
  T01 to T21.
- Resolution: 10-minute SCADA statistics, plus daily summaries and event logs.
- Full published dataset spans Jan 2016 to Aug 2024. The working copy in this repository covers
  **2020 to 2024** (see `data/tables/`).

### Layout

```
data/
  references/   Dataset documentation - START HERE to understand any field/table
  tables/       SCADA CSV exports, partitioned by year then by month
    2020/ ... 2024/   files named tbl<Name>_<YYYY>_<MM>.csv
```

The CSV data files under `data/tables/**` and the year `.zip` archives are
git-ignored (large, local only); the reference documentation is tracked.

### Reference files (the source of truth for meaning)

Consult these before interpreting any column or table.

- `Hill_of_Towie_tables_description.csv` - what each table holds.
- `Hill_of_Towie_turbine_fields_description.csv` - turbine signal fields, tables, and units.
- `Hill_of_Towie_grid_fields_description.csv` - grid-station signal fields and units.
- `Hill_of_Towie_turbine_metadata.csv` - per-turbine location, model, ratings, operations date.
- `Hill_of_Towie_alarms_description.csv` - alarm/event code descriptions.
- `Hill_of_Towie_AeroUp_install_dates.csv` - per-turbine AeroUp upgrade windows (2021-2023).

### Key context

Distilled context to work faster; each item names its source. Verify against that source before
relying on it (per hard constraint 2).

- **Turbine identity.** `StationId` / `StationNr` values 2304510-2304530 map to turbines T01-T21
  (`Hill_of_Towie_turbine_metadata.csv`, 'Station ID' and 'Turbine Name').
- **Turbines are near-identical.** All 21 share the same model (Siemens SWT-2.3-VS-82), 2300 kW
  rating, 59 m hub, 82 m rotor, and commissioning date 2012-05-12; only latitude/longitude differ
  (`Hill_of_Towie_turbine_metadata.csv`). Cross-turbine differences therefore come from position,
  wind/wake exposure, upgrades and faults -- not hardware or age.
- **Table families** (`Hill_of_Towie_tables_description.csv`): nine per-turbine 10-minute
  `tblSCTur*` tables, `tblDailySummary` (daily aggregates), `tblAlarmLog` (event log), and two
  farm-level grid-monitoring-station tables (`tblGrid`, `tblGridScientific`).
- **Study target.** Turbine active power `wtc_ActPower_mean` (kW) lives in `tblSCTurGrid`
  (`Hill_of_Towie_turbine_fields_description.csv`).
- **Three-phase electrical signals.** Voltage/current fields carry phase suffixes R/S/T
  (`tblSCTurGrid`) or L1/L2/L3 (`tblGrid`); these are the three lines of the AC supply (field
  descriptions document "Phase R/S/T"; the three-phase naming itself is general electrical
  convention).
- **Alarm codes** carry a `Stopping` flag (1 = stopping, 0 = non-stopping) in
  `Hill_of_Towie_alarms_description.csv`, joinable to `tblAlarmLog.Alarmcode`.
- **Structural breaks and schema drift.** AeroUp upgrades ran per-turbine across 2021-2023
  (`Hill_of_Towie_AeroUp_install_dates.csv`); several tables also gained columns in 2023 and some
  numeric fields switch integer->float mid-2022 (derived observations, see the per-table reviews in
  `docs/agent-summary-research/`).
