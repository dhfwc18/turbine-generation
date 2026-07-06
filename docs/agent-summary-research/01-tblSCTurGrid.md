# tblSCTurGrid

## 1. Summary

tblSCTurGrid holds "Turbine grid-related measurements [10min]" (tables_description.csv), i.e.
per-turbine electrical/grid signals aggregated over each 10-minute interval. Each row is keyed
by a `TimeStamp` (10-minute cadence, e.g. `2020-01-01 00:00:00`) plus a `StationId`; the 21
turbines T01-T21 appear as StationIds 2304510-2304530 (all 21 observed in 2020/tblSCTurGrid_2020_01.csv).
This table carries the study's target signal `wtc_ActPower_mean` (Active power, kW), documented in
turbine_fields_description.csv, making it central to predicting a turbine's generation from its
neighbours. Scale: one monthly file is roughly 21 turbines x ~4464 ten-minute intervals;
tblSCTurGrid_2020_01.csv holds 93,728 data lines.

## 2. Fields

Most base signals appear as a family of suffixed statistics (`_min`, `_max`, `_mean`, `_stddev`, and
for some also `_endvalue`) over the 10-minute window. turbine_fields_description.csv documents only
the `_mean` variant of each base signal; the meaning of the base signal is cited from that file and
applied to its suffixed siblings, while the specific statistic (min/max/stddev/endvalue) is an
observation not separately documented.

| Field                                       | Observed type                                 | Unit            | Definition / source                                                                                                                                |
| ------------------------------------------- | --------------------------------------------- | --------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| TimeStamp                                   | ISO-like timestamp `YYYY-MM-DD HH:MM:SS`      | n/a             | Interval start time; 10-min cadence. Not separately documented in reference files (implied by tables_description.csv "[10min]").                   |
| StationId                                   | integer                                       | n/a             | Turbine station identifier 2304510-2304530; maps to T01-T21 per turbine_metadata 'Station ID'.                                                     |
| wtc_VoltPhR_{min,max,mean,stddev}           | float                                         | V               | Voltage Phase R; turbine_fields_description.csv documents `wtc_VoltPhR_mean`.                                                                      |
| wtc_VoltPhS_{min,max,mean,stddev}           | float                                         | V               | Voltage Phase S; turbine_fields_description.csv documents `wtc_VoltPhS_mean`.                                                                      |
| wtc_VoltPhT_{min,max,mean,stddev}           | float                                         | V               | Voltage Phase T; turbine_fields_description.csv documents `wtc_VoltPhT_mean`.                                                                      |
| wtc_ActPower_{min,max,mean,stddev,endvalue} | float                                         | kW              | Active power (study target); turbine_fields_description.csv documents `wtc_ActPower_mean`.                                                         |
| wtc_AmpPhR_{min,max,mean,stddev}            | float                                         | A               | Current Phase R; turbine_fields_description.csv documents `wtc_AmpPhR_mean`.                                                                       |
| wtc_AmpPhS_{min,max,mean,stddev}            | float                                         | A               | Current Phase S; turbine_fields_description.csv documents `wtc_AmpPhS_mean`.                                                                       |
| wtc_AmpPhT_{min,max,mean,stddev}            | float                                         | A               | Current Phase T; turbine_fields_description.csv documents `wtc_AmpPhT_mean`.                                                                       |
| wtc_CosPhi_{min,max,mean,stddev,endvalue}   | float                                         | (dimensionless) | Power Factor; turbine_fields_description.csv documents `wtc_CosPhi_mean` (unit column blank).                                                      |
| wtc_GridFreq_{min,max,mean,stddev}          | float                                         | Hz              | Grid frequency; turbine_fields_description.csv documents `wtc_GridFreq_mean`.                                                                      |
| wtc_ReactPwr_{min,max,mean,stddev,endvalue} | float (observed negative)                     | kVar            | Reactive Power; turbine_fields_description.csv documents `wtc_ReactPwr_mean`.                                                                      |
| wtc_ActRegSt_endvalue                       | string (space-padded, sometimes blank)        | n/a             | End-of-interval active-power regulation/curtailment state; observed `NotActive` = no curtailment in force [inferred: SCADA field-name convention]. |
| wtc_ActPower_Quality_endvalue               | float (observed value `3.0`; sometimes blank) | n/a             | End-of-interval data-quality flag/code for the active-power reading (observed `3.0`) [inferred: SCADA field-name convention].                      |
| wtc_RawPower_{min,max,mean,stddev,endvalue} | float                                         | kW [inferred]   | Raw/unfiltered active-power measurement before signal conditioning, analogous to `wtc_ActPower` [inferred: analogous to a named documented field]. |

## 3. Issues and peculiarities

- Stable schema: header and column count are identical (52 columns) across January files of 2020,
  2021, 2022, 2023 and 2024 (a byte-for-byte header diff of 2020 vs 2024 reported identical).
  No added/removed/renamed/reordered columns were detected across years.
- Space-padded status string: `wtc_ActRegSt_endvalue` stores `NotActive` right-padded with spaces to
  a fixed length of 50 characters (verified length=50 in 2020/tblSCTurGrid_2020_01.csv). An analyst
  must strip trailing whitespace before comparing or grouping.
- Blank fields observed: in 2022/tblSCTurGrid_2022_06.csv and 2024/tblSCTurGrid_2024_08.csv,
  `wtc_ActRegSt_endvalue` has empty values `[]` alongside the padded `NotActive`; `wtc_ActPower_Quality_endvalue`
  also shows blank cells (2020/tblSCTurGrid_2020_01.csv), i.e. missing values are encoded as empty
  strings, not a sentinel number.
- Undocumented columns: `wtc_ActRegSt_endvalue`, `wtc_ActPower_Quality_endvalue`, and the `wtc_RawPower_*`
  family are absent from all reference files (grep of data/references found no match), so their
  meaning and units are unknown. `wtc_RawPower` looks power-related and distinct from the documented
  `wtc_ActPower`, but this is not confirmed by documentation.
- Sign convention: `wtc_ReactPwr_*` values are negative in observed rows (e.g. mean around -376 in
  2020, around -68 in 2024). Sign meaning (import/export of reactive power) is not documented in
  reference files.
- Suffix coverage is uneven: only `wtc_ActPower`, `wtc_CosPhi`, `wtc_ReactPwr`, and `wtc_RawPower`
  carry an `_endvalue`; voltage, current, and grid-frequency signals do not. Reference documentation
  lists only the `_mean` variant, so `_min`/`_max`/`_stddev`/`_endvalue` meanings are inferred from
  the suffix, not documented.
- Month boundary overlap: the last data row of 2020/tblSCTurGrid_2020_01.csv carries TimeStamp `2020-02-01 00:00:00`,
  i.e. the first interval of the following month is included at the file tail. Care is needed to
  avoid double-counting that interval when concatenating consecutive monthly files.
- Encoding note: reference file entries for temperature units use a non-ASCII degree/C glyph, but
  tblSCTurGrid fields observed here are numeric/ASCII; no encoding anomaly seen in this table's data
  rows.
