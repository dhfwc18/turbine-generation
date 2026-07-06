# tblGrid

## 1. Summary

tblGrid holds "Signals from grid monitoring stations [10min]" (tables_description.csv) -- these are
farm-level grid-meter station readings at a 10-minute cadence, not per-turbine measurements. Each row
is keyed by TimeStamp plus Station, where Station identifies the grid monitoring station (a small
domain distinct from the per-turbine StationId); across the sampled files only a single station
value (91) appears. The table is relevant to farm-level electrical behaviour: exported/imported
active and reactive energy, power factor and grid frequency. Documented electrical fields (export/import
energies in kWh/kVarh, Frequency in Hz, PowerFactor) are defined in grid_fields_description.csv;
several header columns are not covered there and are treated as undocumented.

## 2. Fields

| Field               | Observed type                           | Unit                              | Definition / source                                                                                                                                   |
| ------------------- | --------------------------------------- | --------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| TimeStamp           | datetime string (`YYYY-MM-DD HH:MM:SS`) | Not documented in reference files | Record timestamp (key); Not documented in reference files                                                                                             |
| Station             | integer (observed: 91)                  | Not documented in reference files | Grid monitoring station identifier (key); Not documented in reference files                                                                           |
| WPSStatus           | integer (observed: 0)                   | Not documented in reference files | Wind power station status code (observed 0) [inferred: grid-meter/SCADA field-name convention] (low confidence)                                       |
| TimestampStation    | datetime string (`YYYY-MM-DD HH:MM:SS`) | Not documented in reference files | Station's own clock timestamp, distinct from record TimeStamp [inferred: grid-meter/SCADA field-name convention]                                      |
| CurrentL1           | float                                   | A [inferred]                      | AC line current on phase L1 [inferred: general electrical-engineering three-phase; analogous to documented grid current fields]                       |
| CurrentL2           | float                                   | A [inferred]                      | AC line current on phase L2 [inferred: general electrical-engineering three-phase; analogous to documented grid current fields]                       |
| CurrentL3           | float                                   | A [inferred]                      | AC line current on phase L3 [inferred: general electrical-engineering three-phase; analogous to documented grid current fields]                       |
| VoltageL1           | float                                   | V [inferred]                      | AC line voltage on phase L1 [inferred: general electrical-engineering three-phase; analogous to documented grid voltage fields]                       |
| VoltageL2           | float                                   | V [inferred]                      | AC line voltage on phase L2 [inferred: general electrical-engineering three-phase; analogous to documented grid voltage fields]                       |
| VoltageL3           | float                                   | V [inferred]                      | AC line voltage on phase L3 [inferred: general electrical-engineering three-phase; analogous to documented grid voltage fields]                       |
| ActivePower         | float                                   | kW [inferred]                     | Instantaneous active (real) power at grid station [inferred: analogous to documented grid Active Power field; grid-meter/SCADA field-name convention] |
| ReActivePower       | float                                   | kVar [inferred]                   | Instantaneous reactive power at grid station [inferred: analogous to documented grid Reactive Power field; general electrical-engineering]            |
| ActivePowerExport   | float                                   | kWh                               | "Exported Active Power" (grid_fields_description.csv)                                                                                                 |
| ReActivePowerExport | float                                   | kVarh                             | "Exported Reactive Power" (grid_fields_description.csv)                                                                                               |
| ActivePowerImport   | float                                   | kWh                               | "Imported Active Power" (grid_fields_description.csv)                                                                                                 |
| ReActivePowerImport | float                                   | kVarh                             | "Imported Reactive Power" (grid_fields_description.csv)                                                                                               |
| DigitalInputBlock1  | empty in all sampled rows               | Not documented in reference files | Digital-input bitfield/register block 1 (empty in sample) [inferred: grid-meter/SCADA field-name convention] (low confidence)                         |
| DigitalInputBlock2  | empty in all sampled rows               | Not documented in reference files | Digital-input bitfield/register block 2 (empty in sample) [inferred: grid-meter/SCADA field-name convention] (low confidence)                         |
| DigitalInputBlock3  | empty in all sampled rows               | Not documented in reference files | Digital-input bitfield/register block 3 (empty in sample) [inferred: grid-meter/SCADA field-name convention] (low confidence)                         |
| DigitalInputBlock4  | empty in all sampled rows               | Not documented in reference files | Digital-input bitfield/register block 4 (empty in sample) [inferred: grid-meter/SCADA field-name convention] (low confidence)                         |
| GridTHD             | float                                   | % [inferred]                      | Grid total harmonic distortion [inferred: general electrical-engineering THD; grid-meter/SCADA field-name convention]                                 |
| PowerFactor         | float (can be negative)                 | (no unit given)                   | "Power Factor (cos phi)" (grid_fields_description.csv; Unit column blank)                                                                             |
| Frequency           | float                                   | Hz                                | "Frequency" (grid_fields_description.csv)                                                                                                             |

Note: grid_fields_description.csv also documents Active/Reactive Energy, Active/Reactive Power,
3-phase Mean Voltage and 3-phase Mean Current, but those rows are attributed to the tblGridScientific
table (with different manufacturer field names such as VoltageMean, CurrentMean), so they are not
mapped to the tblGrid columns above.

## 3. Issues and peculiarities

- Single grid station: the Station field has exactly one distinct value, 91, across every sampled
  file (2020-01, 2022-06, 2024-01). Despite the "monitoring stations" plural in the table
  description, only one station is present in this working copy. Station 91 does not correspond to
  the per-turbine StationId domain.
- WPSStatus: only the value 0 was observed in all sampled files (2020-01, 2022-06, 2024-01). No
  other status values seen; meaning is not documented in reference files.
- TimestampStation vs TimeStamp: TimeStamp sits on exact 10-minute boundaries (`00:00:00`,
  `00:10:00`), while TimestampStation is a near-but-not-identical station-clock time (for example
  TimeStamp `2020-01-01 00:00:00` pairs with TimestampStation `2019-12-31 23:59:59`, and `00:10:00`
  pairs with `00:09:56`). The two clocks can differ by a few seconds and even cross a day boundary;
  in the 2024 sample they often coincide exactly. Purpose of the second timestamp is not documented
  in reference files.
- DigitalInputBlock1..4: all four columns are empty in every sampled row (0 non-empty rows in 2020-01,
  none seen in 2022-06). These columns are opaque -- always blank in the sample and not documented
  in reference files.
- Export/import magnitudes look like cumulative meter registers rather than per-interval values:
  ActivePowerExport reads ~8.95e8 in 2020-01 and grows monotonically row to row (895288000 -> 895291840 -> 895296000),
  and ReActivePowerImport similarly increments. Reference documents them only as exported/imported
  active/reactive energy in kWh/kVarh; whether they are running totals or interval values is not
  documented, so this is treated as an observation, not a stated fact.
- Sign conventions: ActivePower is positive while ReActivePower is negative in the samples (e.g.
  22.03 vs -6.05); PowerFactor can be negative (e.g. -0.096, -0.839 in 2024-01). Reference files do
  not document the sign conventions.
- Some electrical fields have missing/blank values in places (all DigitalInputBlock columns), but
  the core energy, voltage, current, frequency and power-factor columns are populated in the sampled
  rows.
