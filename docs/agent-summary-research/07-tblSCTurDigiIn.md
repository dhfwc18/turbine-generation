# tblSCTurDigiIn

## 1. Summary

Per `Hill_of_Towie_tables_description.csv`, this table holds "Turbine digital input signals [10min]" -- that is, per-turbine digital (binary/status) input channels aggregated over each 10-minute SCADA interval. Each row is keyed by `TimeStamp` (10-minute cadence) and `StationId` (one of the 21 turbines, StationId 2304510-2304530 = T01-T21). Each digital signal is represented by a group of three suffixed columns (`_counts`, `_endvalue`, `_timeon`). Field-level documentation is sparse: none of this table's signal fields appear in `Hill_of_Towie_turbine_fields_description.csv` (0 rows reference `tblSCTurDigiIn`), so the meaning and units of individual signals are undocumented and treated as unknown.

## 2. Fields

Column layout is `TimeStamp`, `StationId`, then a repeating triple (`_counts`, `_endvalue`, `_timeon`) for each digital-input signal. The 36 signals present in all years, plus `wtc_PowerRed` added in 2022 (see Section 3), are listed below grouped by signal base name.

| Field                 | Observed type                                                                                         | Unit                              | Definition / source                                                                            |
| --------------------- | ----------------------------------------------------------------------------------------------------- | --------------------------------- | ---------------------------------------------------------------------------------------------- |
| TimeStamp             | Datetime string (e.g. `2020-01-01 00:00:00`), 10-min cadence                                          | Not documented in reference files | Not documented in reference files (record timestamp; cadence per tables_description "[10min]") |
| StationId             | Integer (2304510-2304530)                                                                             | n/a                               | Not documented in reference files (turbine identifier; T01-T21 per project mapping)            |
| wtc_<Signal>_counts   | Numeric; integer-valued (0 seen). Formatted as integer in 2020-2022/03, as float (`0.0`) from 2022/04 | count [inferred]                  | Activations of the digital input in interval [inferred: SCADA digital-IO naming convention]    |
| wtc_<Signal>_endvalue | Numeric; observed values 0 and 1 (binary-like). Integer then float format (see Section 3)             | 0/1 [inferred]                    | Digital input state at interval end (0/1) [inferred: SCADA digital-IO naming convention]       |
| wtc_<Signal>_timeon   | Numeric; observed 0 and 600 (600 = seconds in a 10-min interval; unit NOT stated for this table)      | s [inferred]                      | Seconds digital input was active in interval [inferred: SCADA digital-IO naming convention]    |

Signal base names (`wtc_<name>_counts` / `_endvalue` / `_timeon` for each): SmokeNac, SmokeTra, TORGear, TOROffli, TORPitch, TORYaw, UPSBypas, UpsLineF, UPSLowBt, UVLightn, Windvan2, Windvane, Y1LubPis, YawLubGr, BrakLin1, BrakLin2, DAMAlarm, EmergInp, ExtStop, GBLubGr, GBLubPis, GearLevl, HCUFeedb, HydLevel, HydrFilt, IceRelay, Lightnin, LubPistA, LubPistB, LubPistC, MainBPos, MBLubGr, MBLubPis, VisibMed, VisibOk, VisibHig, and (from 2022-04) PowerRed.

None of the individual `wtc_*` signal fields, nor the `_counts` / `_endvalue` / `_timeon` suffixes for this table, are described in `Hill_of_Towie_turbine_fields_description.csv`. (The `_timeon` suffix does appear for a different table, `tblSCTurFlag`, where it is given the unit "seconds"; that documentation is not stated to apply to `tblSCTurDigiIn`, so it is treated as unknown here.)

## 3. Issues and peculiarities

- Schema change mid-2022: files for 2020-01 through 2022-03 have 110 columns; from 2022-04 onward files have 113 columns. The three added columns are `wtc_PowerRed_counts`, `wtc_PowerRed_endvalue`, `wtc_PowerRed_timeon`, appended at the end of the row. Confirmed by month-by-month header counts across 2022 (2022-03 = 110, 2022-04 = 113) and present in 2023-01, 2023-06, 2024-01.
- Numeric formatting change at the same boundary: in 2020-01 through 2022-03, values are written as integers (e.g. `0`, `1`, `600`); from 2022-04 onward the same fields are written as floats (e.g. `0.0`, `1.0`, `600.0`). This is a formatting/representation change only, observed directly in 2022-03 vs 2022-04 sample rows.
- No missing added columns are back-filled: the earlier files simply lack the `wtc_PowerRed` triple entirely (they are not present as empty columns), so any cross-year concatenation must align on names, not position.
- `_endvalue` values observed as 0/1 (binary/status-like) and `_timeon` observed as 0 or 600 in 10-min intervals; however no reference file states the meaning or unit of these fields for this table, so interpretations are unconfirmed.
- Scale: each monthly file is large (2020-01 has 93,728 lines including header; 2024-01 has 93,486), consistent with 21 turbines x 10-minute records across a month.
