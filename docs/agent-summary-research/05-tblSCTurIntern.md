# tblSCTurIntern

## 1. Summary

`tblSCTurIntern` holds per-turbine "Turbine internal signals [10min]" as described verbatim in
`Hill_of_Towie_tables_description.csv`. Each row is one turbine at one 10-minute timestamp, keyed by
`(TimeStamp, StationId)`, where `StationId` values 2304510-2304530 map to turbines T01-T21. The table
captures internal/auxiliary signals (a supply voltage, an analogue reference, a data-link receive
counter) plus two end-of-interval status strings. Field-level documentation is sparse: none of the
specific `wtc_*` signal names in this table appear in `Hill_of_Towie_turbine_fields_description.csv`
or `Hill_of_Towie_grid_fields_description.csv`, so most fields are marked as not documented and their
meaning is treated as unknown. This table is auxiliary to the generation-prediction study and does
not carry a direct power-output signal.

## 2. Fields

| Field                          | Observed type                                         | Unit                              | Definition / source                                                                                                                                                                                                                                                      |
| ------------------------------ | ----------------------------------------------------- | --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| TimeStamp                      | Datetime string (`YYYY-MM-DD HH:MM:SS`, 10-min steps) | Not documented in reference files | Interval timestamp (key). Field itself not listed in field reference files; role inferred only from format                                                                                                                                                               |
| StationId                      | Integer (2304510-2304530)                             | Not documented in reference files | Turbine station identifier (key). Per CLAUDE.md / project mapping, 2304510-2304530 = T01-T21                                                                                                                                                                             |
| wtc_ValSuppV_min               | Float (approx. 24.2-24.4 in sample)                   | V [inferred]                      | Internal supply voltage, interval minimum (~24 V observed; likely a 24 V DC control-supply rail); base name absent from field references [inferred: SCADA field-name convention (ValSuppV = supply voltage), controller domain knowledge; low confidence]                |
| wtc_ValSuppV_max               | Float                                                 | V [inferred]                      | Internal supply voltage, interval maximum [inferred: SCADA field-name convention (ValSuppV = supply voltage); low confidence]                                                                                                                                            |
| wtc_ValSuppV_mean              | Float                                                 | V [inferred]                      | Internal supply voltage, interval mean [inferred: SCADA field-name convention (ValSuppV = supply voltage); low confidence]                                                                                                                                               |
| wtc_ValSuppV_stddev            | Float                                                 | V [inferred]                      | Internal supply voltage, interval standard deviation [inferred: SCADA field-name convention (ValSuppV = supply voltage); low confidence]                                                                                                                                 |
| wtc_AnaPiRef_min               | Float (approx. -1.3 to -0.6 in sample)                | Not documented in reference files | Analogue reference signal for an internal PI/pitch control loop, interval minimum; base name absent from field references [inferred: SCADA field-name convention (Ana=analogue, Pi=PI-controller/pitch, Ref=reference); low confidence]                                  |
| wtc_AnaPiRef_max               | Float                                                 | Not documented in reference files | Analogue internal PI/pitch reference, interval maximum [inferred: SCADA field-name convention (Ana=analogue, Pi=PI-controller/pitch, Ref=reference); low confidence]                                                                                                     |
| wtc_AnaPiRef_mean              | Float                                                 | Not documented in reference files | Analogue internal PI/pitch reference, interval mean [inferred: SCADA field-name convention (Ana=analogue, Pi=PI-controller/pitch, Ref=reference); low confidence]                                                                                                        |
| wtc_AnaPiRef_stddev            | Float                                                 | Not documented in reference files | Analogue internal PI/pitch reference, interval standard deviation [inferred: SCADA field-name convention (Ana=analogue, Pi=PI-controller/pitch, Ref=reference); low confidence]                                                                                          |
| wtc_DataLink_RecvSec_min       | Float (approx. 0-19 in sample)                        | Not documented in reference files | Internal data-link receive counter/timer (e.g. seconds since last receive, or receive count), interval minimum; base name absent from field references [inferred: SCADA field-name convention (DataLink=comms link, Recv=receive, Sec=seconds/count); low confidence]    |
| wtc_DataLink_RecvSec_mean      | Float                                                 | Not documented in reference files | Internal data-link receive counter/timer, interval mean [inferred: SCADA field-name convention (DataLink=comms link, Recv=receive, Sec=seconds/count); low confidence]                                                                                                   |
| wtc_DataLink_RecvSec_endvalue  | Float                                                 | Not documented in reference files | Internal data-link receive counter/timer, value at interval end [inferred: SCADA field-name convention (DataLink=comms link, Recv=receive, Sec=seconds/count); low confidence]                                                                                           |
| wtc_OrStpDat_Status_endvalue   | Categorical string (observed: `Inactive`)             | Not documented in reference files | Operational-stop-data status at interval end (observed `Inactive`); likely flags whether an operational-stop record is active; base name absent from field references [inferred: SCADA field-name convention (OrStp=operational stop, Dat=data, Status); low confidence] |
| wtc_OrStpDat_LampStat_endvalue | Categorical string (observed: `NotInst.`)             | Not documented in reference files | Operational-stop-data lamp/indicator status at interval end (observed `NotInst.` = not installed); base name absent from field references [inferred: SCADA field-name convention (LampStat=lamp/indicator status); low confidence]                                       |

## 3. Issues and peculiarities

- Most fields are undocumented. Of the 15 columns, only the table itself is described (in
  `Hill_of_Towie_tables_description.csv`). None of the specific `wtc_*` signal base names
  (`wtc_ValSuppV`, `wtc_AnaPiRef`, `wtc_DataLink_RecvSec`, `wtc_OrStpDat_Status`,
  `wtc_OrStpDat_LampStat`) appear in `Hill_of_Towie_turbine_fields_description.csv` (which does list
  55 other `wtc_*` fields) or in `Hill_of_Towie_grid_fields_description.csv`. Units and true meaning
  are therefore unknown.
- Schema is stable across all sampled years. Line 1 of `tblSCTurIntern_<YEAR>_01.csv` has exactly 15
  columns with identical names and order for 2020, 2021, 2022, 2023 and 2024. No columns were added,
  removed or renamed.
- Only two aggregation stats for `wtc_DataLink_RecvSec`. Unlike `wtc_ValSuppV` and `wtc_AnaPiRef`
  (which each carry min/max/mean/stddev), `wtc_DataLink_RecvSec` provides only `_min`, `_mean` and
  `_endvalue` (no `_max`, no `_stddev`), and the two status fields carry only `_endvalue`. The set of
  statistics differs per underlying signal.
- Missing values encoded as empty strings. In `tblSCTurIntern_2020_01.csv`, 6 rows have empty values
  for the `wtc_ValSuppV_*`, `wtc_AnaPiRef_*`, `wtc_OrStpDat_Status_endvalue` and
  `wtc_OrStpDat_LampStat_endvalue` fields while `wtc_DataLink_RecvSec_*` remain populated
  (e.g. `2020-01-08 09:50:00,2304511`). Missing data is blank, not a sentinel number.
- Categorical fields show near-constant single values in the sampled month. In
  `tblSCTurIntern_2020_01.csv`, `wtc_OrStpDat_Status_endvalue` is `Inactive` for all non-blank rows
  and `wtc_OrStpDat_LampStat_endvalue` is `NotInst.` for all non-blank rows. Whether other values
  occur elsewhere in the dataset was not exhaustively checked.
- Scale: `tblSCTurIntern_2020_01.csv` has 93,734 lines (approx. 93,733 data rows), consistent with 21
  turbines x 6 records/hour x 24 hours x 31 days.
- All 21 station ids (2304510-2304530) are present in the sampled 2020-01 file.
