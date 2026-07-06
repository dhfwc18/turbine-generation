# tblGridScientific

## 1. Summary

`tblGridScientific` holds signals from grid monitoring stations "including calculated
signals" at a 10-minute cadence (tables_description.csv). Each row is keyed by
`TimeStamp` plus `Station`. It is farm-level (grid-station) rather than per-turbine, and
its active-power / active-energy signals are relevant for cross-checking the sum of
individual turbine outputs. It overlaps `tblGrid` (also "Signals from grid monitoring
stations [10min]" per tables_description.csv) but adds per-interval Min/Max/Mean/SD
statistics for power, voltage and current. Units for the documented signals come from
grid_fields_description.csv (ActiveEnergy / ReActiveEnergy in MWh, ActivePowerMean in MW,
VoltageMean in kV, CurrentMean in A).

## 2. Fields

Observed types are inferred from sample values only (Jan 2020 and Jan 2024). Units and
definitions are cited from grid_fields_description.csv where documented; the `{Min,Max,SD}`
statistical variants share the base signal's unit but are not individually listed in the
reference.

| Field             | Observed type                                         | Unit                              | Definition / source                                                                                     |
| ----------------- | ----------------------------------------------------- | --------------------------------- | ------------------------------------------------------------------------------------------------------- |
| TimeStamp         | Timestamp string (`YYYY-MM-DD HH:MM:SS`)              | Not documented in reference files | Not documented in reference files (10-min interval timestamp; key)                                      |
| Station           | Integer (observed value `91`)                         | Not documented in reference files | Not documented in reference files (grid monitoring station identifier; key)                             |
| WPSStatus         | Integer (observed `0`)                                | Dimensionless flag [inferred]     | WPS grid-station status code; observed constant 0 [inferred: grid-meter/SCADA field-name convention]    |
| DataOk            | Integer / blank (observed `1` in 2020, blank in 2024) | Dimensionless flag [inferred]     | Interval data-quality flag (1 = valid/OK) [inferred: field-name convention; data-quality domain]        |
| ActiveEnergy      | Numeric (integer in 2020, decimal in 2024)            | MWh                               | "Active Energy" (grid_fields_description.csv)                                                           |
| ReActiveEnergy    | Numeric (can be negative)                             | MWh                               | "Reactive Energy" (grid_fields_description.csv)                                                         |
| ActivePowerMin    | Numeric (decimal)                                     | MW                                | "Active Power" base signal (grid_fields_description.csv); Min variant not separately documented         |
| ActivePowerMax    | Numeric (decimal)                                     | MW                                | "Active Power" base signal (grid_fields_description.csv); Max variant not separately documented         |
| ActivePowerMean   | Numeric (decimal)                                     | MW                                | "Active Power" (grid_fields_description.csv)                                                            |
| ActivePowerSD     | Blank in all sampled rows                             | MW                                | "Active Power" base signal (grid_fields_description.csv); SD variant not separately documented          |
| ReActivePowerMin  | Numeric (can be negative)                             | MVar                              | "Reactive Power" base signal (grid_fields_description.csv); Min variant not separately documented       |
| ReActivePowerMax  | Numeric (can be negative)                             | MVar                              | "Reactive Power" base signal (grid_fields_description.csv); Max variant not separately documented       |
| ReActivePowerMean | Numeric (can be negative)                             | MVar                              | "Reactive Power" (grid_fields_description.csv)                                                          |
| ReActivePowerSD   | Blank in all sampled rows                             | MVar                              | "Reactive Power" base signal (grid_fields_description.csv); SD variant not separately documented        |
| VoltageMin        | Numeric (decimal)                                     | kV                                | "3-phase Mean Voltage" base signal (grid_fields_description.csv); Min variant not separately documented |
| VoltageMax        | Numeric (decimal)                                     | kV                                | "3-phase Mean Voltage" base signal (grid_fields_description.csv); Max variant not separately documented |
| VoltageMean       | Numeric (decimal)                                     | kV                                | "3-phase Mean Voltage" (grid_fields_description.csv)                                                    |
| VoltageSD         | Blank in all sampled rows                             | kV                                | "3-phase Mean Voltage" base signal (grid_fields_description.csv); SD variant not separately documented  |
| CurrentMin        | Numeric                                               | A                                 | "3-phase Mean Current" base signal (grid_fields_description.csv); Min variant not separately documented |
| CurrentMax        | Numeric                                               | A                                 | "3-phase Mean Current" base signal (grid_fields_description.csv); Max variant not separately documented |
| CurrentMean       | Numeric                                               | A                                 | "3-phase Mean Current" (grid_fields_description.csv)                                                    |
| CurrentSD         | Blank in all sampled rows                             | A                                 | "3-phase Mean Current" base signal (grid_fields_description.csv); SD variant not separately documented  |
| Energy            | Blank in all sampled rows                             | Not documented in reference files | Interval energy total; observed empty [inferred: field-name convention (low confidence)]                |

## 3. Issues and peculiarities

- Single grid station observed: `Station` had exactly one distinct value, `91`, in both
  Jan 2020 and Jan 2024 (count = 1). No other station appears in the sampled files.
- `WPSStatus` was constant `0` across all sampled rows in both 2020 and 2024.
- `DataOk` differs between years: constant `1` in Jan 2020 but entirely blank in Jan 2024.
  Its meaning is not documented in reference files, so the change cannot be interpreted.
- The four `*SD` columns (ActivePowerSD, ReActivePowerSD, VoltageSD, CurrentSD) were blank
  in every sampled row of both years (nonblank count = 0), despite the header advertising a
  Min/Max/Mean/SD statistical set.
- The final `Energy` column was blank in every sampled row of both years (nonblank count =
  0\) and is not documented in grid_fields_description.csv. `ActiveEnergy` (a distinct,
  populated column, documented as "Active Energy" in MWh) is present and non-empty. Because
  `Energy` carries no observed values, no relationship or redundancy between `ActiveEnergy`
  and `Energy` could be established; do not assume they are equivalent.
- Numeric representation changed between years: 2020 energy/current values are written as
  integers (e.g. ActiveEnergy `3090`, CurrentMean `318`) while 2024 values are written as
  decimals (e.g. ActiveEnergy `114.0`, CurrentMean `143.0`). This is a formatting
  difference in the sampled data; underlying units are unchanged.
- Unit scale versus `tblGrid`: per grid_fields_description.csv, this table reports energy in
  MWh and active power in MW, whereas `tblGrid` documents its active/reactive power fields
  (ActivePowerExport/Import, ReActivePowerExport/Import) in kWh / kVarh. Stated as observed
  from the reference file, the two tables use different (MWh/MW vs kWh/kVarh) unit scales.
- `ActiveEnergy` in 2024 includes negative and zero values (e.g. `-6.0`, `0.0`), while
  `ReActiveEnergy` and `ReActivePower*` are commonly negative in both years.
- File scale: Jan 2020 file has 4411 data rows (4412 lines including header).
