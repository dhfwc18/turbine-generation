# tblSCTurPress

## 1. Summary

`tblSCTurPress` holds turbine pressure measurements at a 10-minute cadence, described in `Hill_of_Towie_tables_description.csv`
as "Turbine pressure measurements [10min]". Each row is identified by the composite key `TimeStamp`
+ `StationId` (one row per turbine per 10-minute interval; StationId 2304510-2304530 maps to
turbines T01-T21). The table records several pressure signals (brake oil, gear oil, brake
accumulator, inverter coolant and others), each summarised by four statistics (`_min`, `_max`, `_mean`, `_stddev`).
Pressure signals may relate to component-level fault detection and turbine operating state, which is
relevant to distinguishing normal from abnormal generation behaviour across neighbouring turbines.

## 2. Fields

Fields are documented in `Hill_of_Towie_turbine_fields_description.csv` only at the `_mean` level;
the definition and unit below are taken from that file and applied to the `_min`/`_max`/`_mean`/`_stddev`
variants of the same base signal. Observed types are inferred from sample values in the January 2020
and January 2024 files.

| Field                                     | Observed type                                | Unit                              | Definition / source                                                                                                                    |
| ----------------------------------------- | -------------------------------------------- | --------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| TimeStamp                                 | datetime string (e.g. `2020-01-01 00:00:00`) | Not documented in reference files | Not documented in reference files (observed: 10-minute interval timestamp)                                                             |
| StationId                                 | integer (e.g. `2304510`)                     | Not documented in reference files | Not documented in reference files (per CLAUDE.md / task: turbine station id, 2304510-2304530 = T01-T21)                                |
| wtc_BrakPres_min / _max / _mean / _stddev | float                                        | bar                               | Brake oil pressure (`turbine_fields_description.csv`, row `wtc_BrakPres_mean`)                                                         |
| wtc_GearPres_min / _max / _mean / _stddev | float                                        | bar                               | Gear oil pressure (`turbine_fields_description.csv`, row `wtc_GearPres_mean`)                                                          |
| wtc_HubPresA_min / _max / _mean / _stddev | float                                        | bar? [inferred, low confidence]   | Hub/pitch-system pressure sensor A [inferred: SCADA field-name convention; Siemens SWT-2.3 hydraulic pitch] (low confidence)           |
| wtc_HubPresB_min / _max / _mean / _stddev | float                                        | bar? [inferred, low confidence]   | Hub/pitch-system pressure sensor B [inferred: SCADA field-name convention; Siemens SWT-2.3 hydraulic pitch] (low confidence)           |
| wtc_HubPresC_min / _max / _mean / _stddev | float                                        | bar? [inferred, low confidence]   | Hub/pitch-system pressure sensor C [inferred: SCADA field-name convention; Siemens SWT-2.3 hydraulic pitch] (low confidence)           |
| wtc_HydPress_min / _max / _mean / _stddev | float                                        | bar? [inferred, low confidence]   | Hydraulic system pressure [inferred: SCADA field-name convention; general wind-turbine hydraulics domain knowledge] (low confidence)   |
| wtc_InlPrAft_min / _max / _mean / _stddev | float                                        | bar [inferred]                    | Inlet pressure after a filter [inferred: SCADA field-name abbreviation InlPrAft; general hydraulic/cooling filter domain knowledge]    |
| wtc_InlPrBef_min / _max / _mean / _stddev | float                                        | bar [inferred]                    | Inlet pressure before a filter [inferred: SCADA field-name abbreviation InlPrBef; general hydraulic/cooling filter domain knowledge]   |
| wtc_OfflPres_min / _max / _mean / _stddev | float                                        | bar? [inferred, low confidence]   | Offline/standstill pressure [inferred: SCADA field-name abbreviation OfflPres; general wind-turbine domain knowledge] (low confidence) |
| wtc_InvPress_min / _max / _mean / _stddev | float                                        | bar                               | Inverter coolant pressure (`turbine_fields_description.csv`, row `wtc_InvPress_mean`)                                                  |
| wtc_BrAccPrs_min / _max / _mean / _stddev | float                                        | bar                               | Brake accumulator pressure (`turbine_fields_description.csv`, row `wtc_BrAccPrs_mean`)                                                 |

Column order in the file: TimeStamp, StationId, then the four suffixed statistics for each base
field in the order BrakPres, GearPres, HubPresA, HubPresB, HubPresC, HydPress, InlPrAft, InlPrBef,
OfflPres, InvPress, BrAccPrs (11 base signals x 4 statistics + 2 keys = 46 columns).

## 3. Issues and peculiarities

- Schema is stable: the header has exactly 46 columns and is byte-for-byte identical across January
  of 2020, 2021, 2022, 2023 and 2024. No column additions, removals or renames were observed across
  years.
- Reference coverage is incomplete: of the 11 base pressure signals present in the data, only 4 are
  documented in `turbine_fields_description.csv` (`wtc_BrakPres` = brake oil, `wtc_GearPres` = gear
  oil, `wtc_InvPress` = inverter coolant, `wtc_BrAccPrs` = brake accumulator). The remaining 7
  (`wtc_HubPresA/B/C`, `wtc_HydPress`, `wtc_InlPrAft`, `wtc_InlPrBef`, `wtc_OfflPres`) are not
  documented and their meaning and units are unknown.
- Documented-but-absent field: `turbine_fields_description.csv` lists a fifth `tblSCTurPress` field,
  `wtc_YawPress_mean` (Yaw brake hydraulic pressure, bar), but no `wtc_YawPress` column exists in
  the data files. A `wtc_HydPress` column is present instead; whether these correspond cannot be
  assumed and is not documented.
- Sentinel-like values: `wtc_BrakPres` (`_min`/`_max`/`_mean`) reads `-1.0` with `_stddev` `0.0` for
  some turbines (e.g. StationId 2304510 in both 2020-01 and 2024-01) and `0.0` flat for others (e.g.
  2304511). A negative brake-oil pressure is physically implausible, suggesting `-1.0` may be a
  placeholder/invalid marker, but no reference file documents missing-value encoding, so this is not
  confirmed.
- Magnitude mismatch with the documented "bar" unit: undocumented signals `wtc_HubPresA/B/C` (~220-240),
  `wtc_HydPress` (~207-245) and `wtc_OfflPres` (~76-81) are one to two orders of magnitude larger
  than the documented bar-scale signals such as `wtc_InvPress` (~1-2) and `wtc_InlPrAft/Bef` (~5-9).
  Because these fields are undocumented, their unit cannot be assumed.
- Scale: `tblSCTurPress_2020_01.csv` has 93,728 lines (including header), consistent with
  ~21 turbines x 6 intervals/hour x 24 hours x 31 days.
