# tblSCTurbine

## 1. Summary

`tblSCTurbine` holds "Turbine signals not categorised in other tables [10min]" per
`Hill_of_Towie_tables_description.csv`. Each row is the set of 10-minute statistics for one turbine
at one timestamp: the natural key is `TimeStamp` + `StationId` (the 21 turbines T01-T21 map to
StationId 2304510-2304530 per `Hill_of_Towie_turbine_metadata.csv`). The signals present cover wind
speed (primary/secondary/active sensors), wind direction, generator and main-shaft RPM, pitch
position/reference, yaw/nacelle position and related quantities, each expanded into `_min`, `_max`,
`_mean`, `_stddev` (or `_endvalue`) variants. This table is central to the study because it carries
the wind-inflow and rotor-state signals that describe each turbine's operating condition.

Observed granularity: roughly 93,000 lines per monthly file (e.g. 93,728 in `tblSCTurbine_2020_01.csv`,
92,595 in `tblSCTurbine_2024_08.csv`), consistent with 21 turbines x ~4,464 ten-minute intervals per
month.

## 2. Fields

Only fields whose `Manufacturer Name` appears in `Hill_of_Towie_turbine_fields_description.csv` with
`Table = tblSCTurbine` are treated as documented. Statistical suffixes (`_min` / `_max` / `_mean` /
`_stddev` / `_endvalue`) are grouped under each base signal. All numeric signal values were observed
as floats; timestamps as ISO `YYYY-MM-DD HH:MM:SS` strings; `StationId` as an integer.

| Field                                         | Observed type                         | Unit           | Definition / source                                                                                                                                       |
| --------------------------------------------- | ------------------------------------- | -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| TimeStamp                                     | ISO timestamp (`YYYY-MM-DD HH:MM:SS`) | -              | Not documented in reference files (row time key)                                                                                                          |
| StationId                                     | integer                               | -              | Not documented in reference files as a field; value maps to a turbine via `Hill_of_Towie_turbine_metadata.csv` ('Station ID'), 2304510-2304530 = T01-T21  |
| wtc_CurTime_endvalue                          | ISO timestamp (`YYYY-MM-DD HH:MM:SS`) | -              | Controller internal clock / current time at interval end [inferred: SCADA field-name convention]                                                          |
| wtc_SecAnemo_{min,max,mean,stddev}            | float                                 | m/s [inferred] | Wind speed from secondary anemometer [inferred: analogous to documented wtc_SeWindSp; SCADA field-name convention]                                        |
| wtc_YawPos_{min,max,mean,stddev}              | float                                 | deg [inferred] | Yaw (nacelle) position angle [inferred: analogous to documented wtc_NacelPos; SCADA field-name convention]                                                |
| wtc_GenRpm_{min,max,mean,stddev}              | float                                 | rpm            | Generator RPM (turbine_fields_description.csv)                                                                                                            |
| wtc_MainSRpm_{min,max,mean,stddev}            | float                                 | rpm            | Main shaft RPM (turbine_fields_description.csv)                                                                                                           |
| wtc_PitchRef_BladeA_{min,max,mean,stddev}     | float                                 | deg [inferred] | Pitch reference/setpoint angle, blade A [inferred: analogous to documented wtc_PitcPosA (pitch angle, blade A); SCADA field-name convention]              |
| wtc_PitchRef_BladeB_{min,max,mean,stddev}     | float                                 | deg [inferred] | Pitch reference/setpoint angle, blade B [inferred: analogous to documented wtc_PitcPosB (pitch angle, blade B); SCADA field-name convention]              |
| wtc_PitchRef_BladeC_{min,max,mean,stddev}     | float                                 | deg [inferred] | Pitch reference/setpoint angle, blade C [inferred: analogous to documented wtc_PitcPosC (pitch angle, blade C); SCADA field-name convention]              |
| wtc_PitcRefA_{min,max,mean,stddev}            | float                                 | deg [inferred] | Pitch reference/setpoint angle, blade A (alternate signal) [inferred: analogous to documented wtc_PitcPosA; SCADA field-name convention] (low confidence) |
| wtc_PriAnemo_{min,max,mean,stddev}            | float                                 | m/s [inferred] | Wind speed from primary anemometer [inferred: analogous to documented wtc_PrWindSp; SCADA field-name convention]                                          |
| wtc_TwrHumid_mean                             | float                                 | % [inferred]   | Tower/nacelle relative humidity [inferred: SCADA field-name convention; general wind-turbine domain knowledge]                                            |
| wtc_PitcPosA_{min,max,mean,stddev}            | float                                 | deg            | Pitch angle, blade A (turbine_fields_description.csv)                                                                                                     |
| wtc_PitcPosB_{min,max,mean,stddev}            | float                                 | deg            | Pitch angle, blade B (turbine_fields_description.csv)                                                                                                     |
| wtc_PitcPosC_{min,max,mean,stddev}            | float                                 | deg            | Pitch angle, blade C (turbine_fields_description.csv)                                                                                                     |
| wtc_PowerRef_endvalue                         | float                                 | kW [inferred]  | Active-power reference/setpoint at interval end [inferred: SCADA field-name convention; general electrical engineering]                                   |
| wtc_ScYawPos_{min,max,mean,stddev}            | float                                 | deg [inferred] | Yaw position (controller/SCADA variant) angle [inferred: SCADA field-name convention; analogous to wtc_YawPos] (low confidence)                           |
| wtc_PrWindSp_{min,max,mean,stddev}            | float                                 | m/s            | Wind speed from primary wind sensor (turbine_fields_description.csv)                                                                                      |
| wtc_SeWindSp_{min,max,mean,stddev}            | float                                 | m/s            | Wind speed from secondary wind sensor (turbine_fields_description.csv)                                                                                    |
| wtc_AcWindSp_{min,max,mean,stddev}            | float                                 | m/s            | Wind speed from active wind sensor (turbine_fields_description.csv)                                                                                       |
| wtc_NacelPos_{min,max,mean,stddev}            | float                                 | deg            | Nacelle yaw angle relative to North (turbine_fields_description.csv)                                                                                      |
| wtc_TetAnFrq_{min,max,mean,stddev}            | float                                 | Hz [inferred]  | Anemometer signal frequency [inferred: SCADA field-name convention] (low confidence)                                                                      |
| wtc_TowerFrq_Frequenc_{min,max,mean,stddev}   | float                                 | Hz [inferred]  | Tower oscillation / natural frequency [inferred: SCADA field-name convention; general mechanical engineering]                                             |
| wtc_BoostAva_{min,max,mean,stddev}            | float                                 | -              | Power-boost available flag/state [inferred: SCADA field-name convention; Siemens SWT-2.3-VS-82 naming]                                                    |
| wtc_BoostAct_{min,max,mean,stddev}            | float                                 | -              | Power-boost active flag/state [inferred: SCADA field-name convention; Siemens SWT-2.3-VS-82 naming] (present from 2023 only)                              |
| wtc_ActualWindDirection_{min,max,mean,stddev} | float                                 | deg            | Actual wind direction (turbine_fields_description.csv) (present from 2023 only)                                                                           |
| wtc_WTOperSt_{min,max,endvalue}               | float                                 | -              | Wind-turbine operating-state code [inferred: SCADA field-name convention; general wind-turbine domain knowledge] (present from 2023 only)                 |

## 3. Issues and peculiarities

- Schema widened over time. Column count is 85 in `tblSCTurbine_2020_01.csv`, `2021_01`, and
  `2022_01`, then 96 in `2023_01` and `2024_01`. The change is a clean append of 11 columns at the
  end of the header (positions 86-96), verified by diffing the 2022 vs 2023 headers: no existing
  column was renamed, removed, or reordered.
- The 11 added columns are `wtc_BoostAct_{min,max,mean,stddev}`,
  `wtc_ActualWindDirection_{min,max,mean,stddev}`, and `wtc_WTOperSt_{min,max,endvalue}`. Any
  analysis spanning 2020-2024 must treat these as absent before 2023.
- Of the documented turbine fields, only `wtc_ActualWindDirection` (the wind-direction signal named
  in the table hint) is documented, and it is one of the columns that does not exist before 2023;
  so documented wind direction is unavailable for 2020-2022 in this table.
- Most columns (including `wtc_SecAnemo`, `wtc_YawPos`, `wtc_PitchRef_*`, `wtc_PriAnemo`,
  `wtc_TwrHumid`, `wtc_PowerRef`, `wtc_ScYawPos`, `wtc_TetAnFrq`, `wtc_TowerFrq_Frequenc`,
  `wtc_BoostAva`, `wtc_BoostAct`, `wtc_WTOperSt`, `wtc_CurTime`) are not listed in any reference
  file; their meaning and units are unknown and must not be inferred.
- Two timestamp-like columns coexist: `TimeStamp` (the row's 10-minute stamp, e.g.
  `2020-01-01 00:00:00`) and `wtc_CurTime_endvalue` (e.g. `2019-12-31 23:59:59` / `23:59:58`),
  which is offset by about one interval and varies slightly between turbines. Their exact
  relationship is not documented.
- Sampled `wtc_BoostAva_*` (2020) and `wtc_BoostAct_*` / `wtc_WTOperSt_*` (2024) rows were all
  `0.0` in the first records inspected; whether these are genuine zeros or a default/flat encoding
  is not documented and was not verified across the full files.
