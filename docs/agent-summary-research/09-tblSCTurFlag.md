# tblSCTurFlag

## 1. Summary

`tblSCTurFlag` holds "Turbine status information [10min]" per the dataset table
catalogue (`Hill_of_Towie_tables_description.csv`). Each row is one 10-minute
interval for one turbine, keyed by `TimeStamp` (10-minute cadence, e.g.
`2020-01-01 00:00:00`) and `StationId` (2304510-2304530, i.e. T01-T21). The
table aggregates status flags, event counters (`_counts`), end-of-interval
states (`_endvalue`) and cumulative durations (`_timeon`, seconds) that describe
whether the turbine was running, ready, or stopped and why. This makes it the
primary source for availability and downtime analysis: the documented
`wtc_ScInOper_timeon` (time running), `wtc_ScReToOp_timeon` (time ready to
operate) and `wtc_ScTurSto_timeon` (time turbine error active) directly quantify
operational versus lost time within each 10-minute period.

## 2. Fields

Only three fields are documented in `Hill_of_Towie_turbine_fields_description.csv`
(all with `Table = tblSCTurFlag`). All other columns are not described in any
reference file; observed types come from sample values in the 2020_01 and
2024_01 files. Numeric columns are formatted as integers up to and including
2022_03 and as floats (`.0`) from 2022_04 onward (see Issues).

| Field                 | Observed type                                            | Unit                                                                      | Definition / source                                                                                                                                            |
| --------------------- | -------------------------------------------------------- | ------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| TimeStamp             | datetime string (`YYYY-MM-DD HH:MM:SS`)                  | n/a (10-min interval)                                                     | Not documented in reference files (key; 10-min cadence per tables_description.csv "[10min]")                                                                   |
| StationId             | integer (2304510-2304530)                                | n/a                                                                       | Not documented in reference files (maps T01-T21 per project notes)                                                                                             |
| wtc_ScYawOpe_counts   | numeric                                                  | count [inferred]                                                          | Number of yaw-operate (nacelle yaw) events in interval [inferred: SCADA status field-name convention; _counts suffix] (low confidence)                         |
| wtc_ScYawOpe_endvalue | numeric                                                  | Not documented in reference files                                         | Yaw-operate state at interval end [inferred: SCADA status field-name convention; _endvalue suffix] (low confidence)                                            |
| wtc_ScYawUnw_counts   | numeric                                                  | count [inferred]                                                          | Number of yaw cable-unwind events in interval [inferred: SCADA status field-name convention; _counts suffix; wind-turbine domain knowledge] (low confidence)   |
| wtc_ScYawUnw_endvalue | numeric                                                  | Not documented in reference files                                         | Yaw cable-unwind state at interval end [inferred: SCADA status field-name convention; _endvalue suffix] (low confidence)                                       |
| wtc_PriAnAct_endvalue | numeric                                                  | Not documented in reference files                                         | Primary-anemometer-active state(?) at interval end [inferred: partial name expansion; _endvalue suffix] (low confidence)                                       |
| wtc_ScAStart_counts   | numeric                                                  | count [inferred]                                                          | Number of auto-start events in interval [inferred: SCADA status field-name convention; _counts suffix; wind-turbine domain knowledge] (low confidence)         |
| wtc_ScAStart_endvalue | numeric                                                  | Not documented in reference files                                         | Auto-start state at interval end [inferred: SCADA status field-name convention; _endvalue suffix] (low confidence)                                             |
| wtc_ScBrakOp_counts   | numeric                                                  | count [inferred]                                                          | Number of brake-operation events in interval [inferred: SCADA status field-name convention; _counts suffix; wind-turbine domain knowledge] (low confidence)    |
| wtc_ScBrakOp_endvalue | numeric                                                  | Not documented in reference files                                         | Brake-operation state at interval end [inferred: SCADA status field-name convention; _endvalue suffix] (low confidence)                                        |
| wtc_ScBrakOp_timeon   | numeric (observed 600)                                   | Not documented in reference files (likely seconds by analogy; not stated) | Seconds with brake operation active in interval [inferred: analogous to documented wtc_Sc*_timeon; _timeon suffix]                                             |
| wtc_ScFrsErr_endvalue | numeric                                                  | Not documented in reference files                                         | First-error code/state at interval end [inferred: SCADA status field-name convention; _endvalue suffix; wind-turbine domain knowledge] (low confidence)        |
| wtc_ScInOper_counts   | numeric                                                  | count [inferred]                                                          | Number of transitions into in-operation (running) state in interval [inferred: analogous to documented wtc_ScInOper_timeon; _counts suffix]                    |
| wtc_ScInOper_endvalue | numeric                                                  | Not documented in reference files                                         | In-operation (running) state at interval end [inferred: analogous to documented wtc_ScInOper_timeon; _endvalue suffix]                                         |
| wtc_ScInOper_timeon   | numeric (observed 600)                                   | seconds                                                                   | "Time running in period" (turbine_fields_description.csv)                                                                                                      |
| wtc_ScReToOp_counts   | numeric                                                  | count [inferred]                                                          | Number of transitions into ready-to-operate state in interval [inferred: analogous to documented wtc_ScReToOp_timeon; _counts suffix]                          |
| wtc_ScReToOp_endvalue | numeric                                                  | Not documented in reference files                                         | Ready-to-operate state at interval end [inferred: analogous to documented wtc_ScReToOp_timeon; _endvalue suffix]                                               |
| wtc_ScReToOp_timeon   | numeric (observed 600)                                   | seconds                                                                   | "Time ready to operate in period" (turbine_fields_description.csv)                                                                                             |
| wtc_ScStartC_counts   | numeric                                                  | count [inferred]                                                          | Number of start-completed events in interval [inferred: SCADA status field-name convention; _counts suffix; wind-turbine domain knowledge] (low confidence)    |
| wtc_ScWindIR_counts   | numeric                                                  | count [inferred]                                                          | Number of wind-in-range events in interval [inferred: SCADA status field-name convention; _counts suffix; wind-turbine domain knowledge] (low confidence)      |
| wtc_ScWindIR_endvalue | numeric                                                  | Not documented in reference files                                         | Wind-in-range state at interval end [inferred: SCADA status field-name convention; _endvalue suffix] (low confidence)                                          |
| wtc_ScWindIR_timeon   | numeric                                                  | s [inferred]                                                              | Seconds with wind in operating range in interval [inferred: analogous to documented wtc_Sc*_timeon; _timeon suffix] (low confidence)                           |
| wtc_OpCode_endvalue   | numeric                                                  | Not documented in reference files                                         | Operation code at interval end [inferred: partial name expansion (OpCode); _endvalue suffix] (low confidence)                                                  |
| wtc_ScEnvSto_counts   | numeric                                                  | count [inferred]                                                          | Number of environment-stop events in interval [inferred: SCADA status field-name convention; _counts suffix; wind-turbine domain knowledge] (low confidence)   |
| wtc_ScEnvSto_endvalue | numeric                                                  | Not documented in reference files                                         | Environment-stop state at interval end [inferred: SCADA status field-name convention; _endvalue suffix] (low confidence)                                       |
| wtc_ScEnvSto_timeon   | numeric                                                  | s [inferred]                                                              | Seconds in environment-stop state in interval [inferred: analogous to documented wtc_Sc*_timeon; _timeon suffix] (low confidence)                              |
| wtc_ScComSto_counts   | numeric                                                  | count [inferred]                                                          | Number of communication-stop events in interval [inferred: SCADA status field-name convention; _counts suffix; wind-turbine domain knowledge] (low confidence) |
| wtc_ScComSto_endvalue | numeric                                                  | Not documented in reference files                                         | Communication-stop state at interval end [inferred: SCADA status field-name convention; _endvalue suffix] (low confidence)                                     |
| wtc_ScComSto_timeon   | numeric                                                  | s [inferred]                                                              | Seconds in communication-stop state in interval [inferred: analogous to documented wtc_Sc*_timeon; _timeon suffix] (low confidence)                            |
| wtc_ScTurSto_counts   | numeric                                                  | count [inferred]                                                          | Number of turbine-stop (turbine error) events in interval [inferred: analogous to documented wtc_ScTurSto_timeon; _counts suffix]                              |
| wtc_ScTurSto_endvalue | numeric                                                  | Not documented in reference files                                         | Turbine-stop (turbine error) state at interval end [inferred: analogous to documented wtc_ScTurSto_timeon; _endvalue suffix]                                   |
| wtc_ScTurSto_timeon   | numeric                                                  | seconds                                                                   | "Time turbine error active in period" (turbine_fields_description.csv)                                                                                         |
| wtc_ScGrdSto_counts   | numeric                                                  | count [inferred]                                                          | Number of grid-stop events in interval [inferred: SCADA status field-name convention; _counts suffix; wind-turbine domain knowledge] (low confidence)          |
| wtc_ScGrdSto_endvalue | numeric                                                  | Not documented in reference files                                         | Grid-stop state at interval end [inferred: SCADA status field-name convention; _endvalue suffix] (low confidence)                                              |
| wtc_ScGrdSto_timeon   | numeric                                                  | s [inferred]                                                              | Seconds in grid-stop state in interval [inferred: analogous to documented wtc_Sc*_timeon; _timeon suffix] (low confidence)                                     |
| wtc_LocRemSt_endvalue | numeric                                                  | Not documented in reference files                                         | Local/remote control state at interval end [inferred: partial name expansion (LocRemSt); _endvalue suffix] (low confidence)                                    |
| wtc_AlarmCde_endvalue | numeric                                                  | Not documented in reference files                                         | Alarm code at interval end [inferred: partial name expansion (AlarmCde); _endvalue suffix] (low confidence)                                                    |
| wtc_BrakStat_endvalue | single-character symbol string (e.g. `=`, `b`)           | Not documented in reference files                                         | Brake status symbol code at interval end; symbol meanings unknown [inferred: partial name expansion (BrakStat); _endvalue suffix] (low confidence)             |
| wtc_GenStat_endvalue  | single-character symbol string (e.g. `G`, `*`)           | Not documented in reference files                                         | Generator status symbol code at interval end; symbol meanings unknown [inferred: partial name expansion (GenStat); _endvalue suffix] (low confidence)          |
| wtc_Turbstat_endvalue | single-character symbol string (e.g. `b`, `o`, `t`, `*`) | Not documented in reference files                                         | Turbine status symbol code at interval end; symbol meanings unknown [inferred: partial name expansion (Turbstat); _endvalue suffix] (low confidence)           |
| wtc_YawStat_endvalue  | single-character symbol string (e.g. `\|`, `<`, `>`)     | Not documented in reference files                                         | Yaw status symbol code at interval end; symbol meanings unknown [inferred: partial name expansion (YawStat); _endvalue suffix] (low confidence)                |
| wtc_TlcStat_endvalue  | numeric                                                  | Not documented in reference files                                         | TLC (turbine load control) state at interval end [inferred: partial name expansion (TlcStat); _endvalue suffix] (low confidence)                               |
| wtc_TlcStat_timeon    | numeric                                                  | s [inferred]                                                              | Seconds in TLC (turbine load control) state in interval [inferred: analogous to documented wtc_Sc*_timeon; _timeon suffix] (low confidence)                    |

## 3. Issues and peculiarities

- Column shape is stable: all five January files (2020-2024) have the same 44
  columns in the same order; header of 2020_01 and 2024_01 is byte-identical.
- Numeric formatting changes mid-2022: values are written as integers through
  2022_03 (e.g. `600`, `5`) and as floats (e.g. `600.0`, `3.0`) from 2022_04
  onward. Confirmed by column `wtc_ScBrakOp_timeon`: `600` in 2022_01/02/03 vs
  `600.0` in 2022_04..2022_07, and by `wtc_ScYawOpe_counts` (`3` in 2022_01 vs
  `2.0` in 2022_07). Consumers should parse these columns as floats to be safe
  across all years.
- Four `_endvalue` status columns hold single-character symbolic codes rather
  than numbers: `wtc_BrakStat_endvalue`, `wtc_GenStat_endvalue`,
  `wtc_Turbstat_endvalue`, `wtc_YawStat_endvalue`. Observed distinct values in
  2020_01 include `=` and `b` (brake), `G` and `*` (generator), `b`/`o`/`t`/`*`
  (turbine), and `|`/`<`/`>` (yaw). No reference file maps these symbols to
  meanings, so their interpretation is unknown.
- Most columns are undocumented: only 3 of 44 fields (the `_timeon` variants of
  ScInOper, ScReToOp, ScTurSto) appear in any reference file. The many
  `_counts` and `_endvalue` signals (yaw, brake, starts, wind, environmental /
  communication / turbine / grid stops, alarm/op codes) are not described.
- Scale: `tblSCTurFlag_2020_01.csv` has 93,728 lines (about 93,727 data rows).
  With 21 turbines over 31 days at 144 intervals/day the theoretical maximum is
  93,744 rows, so a small number of turbine-intervals are absent in that file.
- StationId spans 2304510-2304530 (21 distinct values) in 2020_01, consistent
  with the 21 turbines T01-T21.
