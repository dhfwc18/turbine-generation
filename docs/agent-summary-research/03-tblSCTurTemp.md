# tblSCTurTemp

## 1. Summary

Per `Hill_of_Towie_tables_description.csv`, `tblSCTurTemp` holds "Turbine temperature
measurements [10min]". Each row is a 10-minute SCADA record for one turbine, keyed by
`TimeStamp` (period start) and `StationId`; the 21 turbines appear as StationId 2304510-2304530
(all 21 observed in the January 2020 sample). Each measured temperature signal is stored as four
statistical aggregates over the 10-minute window, carrying the suffixes `_min`, `_max`, `_mean`
and `_stddev`. Documented signals use the unit degC. The table is relevant to the study as a
per-turbine thermal fingerprint (generator windings/bearings, gearbox bearings, gear oil,
transformer, hub, nacelle, ambient, etc.) that can be compared across neighbouring turbines.

## 2. Fields

Base signals are listed once; each expands into `_min`, `_max`, `_mean`, `_stddev` columns unless
noted. "Definition / source" cites `Hill_of_Towie_turbine_fields_description.csv` (which documents
only the `_mean` manufacturer name) where the exact manufacturer name matches; otherwise "Not
documented in reference files". Fields flagged (2023+) are absent in 2020-2022 and first appear in
the January 2023 file.

| Field (base)         | Observed type                                              | Unit            | Definition / source                                                                                  |
| -------------------- | ---------------------------------------------------------- | --------------- | ---------------------------------------------------------------------------------------------------- |
| TimeStamp            | ISO-like timestamp `YYYY-MM-DD HH:MM:SS` (space separator) | -               | Period timestamp (key); not documented in reference files                                            |
| StationId            | integer (2304510-2304530)                                  | -               | Turbine identifier (key); 21 turbines T01-T21 per project mapping; not documented in reference files |
| wtc_A1ExtTmp         | float                                                      | degC [inferred] | Section/cabinet A1 external air temperature sensor [inferred: SCADA field-name convention]           |
| wtc_A3LefTmp         | float                                                      | degC [inferred] | Section/cabinet A3 left-side temperature sensor [inferred: SCADA field-name convention]              |
| wtc_A3RigTmp         | float                                                      | degC [inferred] | Section/cabinet A3 right-side temperature sensor [inferred: SCADA field-name convention]             |
| wtc_A9IntTmp         | float                                                      | degC [inferred] | Section/cabinet A9 internal temperature sensor [inferred: SCADA field-name convention]               |
| wtc_AmbieTmp         | float                                                      | degC            | Ambient temperature (wtc_AmbieTmp_mean, tblSCTurTemp)                                                |
| wtc_BrkTmpGn         | float                                                      | degC [inferred] | Brake temperature, generator side [inferred: SCADA field-name convention]                            |
| wtc_Gen1U1Tm         | float                                                      | degC            | Generator winding temperature 1U1 (wtc_Gen1U1Tm_mean)                                                |
| wtc_Gen1V1Tm         | float                                                      | degC            | Generator winding temperature 1V1 (wtc_Gen1V1Tm_mean)                                                |
| wtc_Gen1W1Tm         | float                                                      | degC            | Generator winding temperature 1W1 (wtc_Gen1W1Tm_mean)                                                |
| wtc_GenBeGTm         | float                                                      | degC            | Generator NDE bearing temperature (wtc_GenBeGTm_mean)                                                |
| wtc_GenBeRTm         | float                                                      | degC            | Generator DE bearing temperature (wtc_GenBeRTm_mean)                                                 |
| wtc_GeOilTmp         | float                                                      | degC            | Gear oil temperature (wtc_GeOilTmp_mean)                                                             |
| wtc_HSGenTmp         | float                                                      | degC            | Gearbox bearing temperature, HS generator side (wtc_HSGenTmp_mean)                                   |
| wtc_HSRotTmp         | float                                                      | degC            | Gearbox bearing temperature, HS rotor side (wtc_HSRotTmp_mean)                                       |
| wtc_HubTemp          | float                                                      | degC            | Hub temperature (wtc_HubTemp_mean)                                                                   |
| wtc_IMSGenTm         | float                                                      | degC            | Gearbox bearing temperature, IMS generator side (wtc_IMSGenTm_mean)                                  |
| wtc_IMSRotTm         | float                                                      | degC            | Gearbox bearing temperature, IMS rotor side (wtc_IMSRotTm_mean)                                      |
| wtc_NacelTmp         | float                                                      | degC            | Nacelle temperature (wtc_NacelTmp_mean)                                                              |
| wtc_TraOilTF         | float                                                      | degC [inferred] | Transformer oil temperature [inferred: analogous to documented wtc_TrafOilT; name differs]           |
| wtc_TraRooTF         | float                                                      | degC [inferred] | Transformer room temperature [inferred: analogous to documented wtc_TraRoomT; name differs]          |
| wtc_ConvWTmp         | float                                                      | degC [inferred] | Converter cooling-water temperature [inferred: SCADA field-name convention]                          |
| wtc_HydOilTm         | float                                                      | degC            | Pitch hydraulic oil temperature (wtc_HydOilTm_mean)                                                  |
| wtc_GFilB1Tm         | float                                                      | degC [inferred] | Grid filter phase 1 temperature [inferred: SCADA field-name convention]                              |
| wtc_GFilB2Tm         | float                                                      | degC [inferred] | Grid filter phase 2 temperature [inferred: SCADA field-name convention]                              |
| wtc_GFilB3Tm         | float                                                      | degC [inferred] | Grid filter phase 3 temperature [inferred: SCADA field-name convention]                              |
| wtc_ReacUTmp         | float                                                      | degC [inferred] | Line reactor (choke) phase U temperature [inferred: SCADA field-name convention]                     |
| wtc_ReacVTmp         | float                                                      | degC [inferred] | Line reactor (choke) phase V temperature [inferred: SCADA field-name convention]                     |
| wtc_ReacWTmp         | float                                                      | degC [inferred] | Line reactor (choke) phase W temperature [inferred: SCADA field-name convention]                     |
| wtc_MainBTmp         | float                                                      | degC            | Main bearing temperature (wtc_MainBTmp_mean)                                                         |
| wtc_DeltaTmp         | float                                                      | degC [inferred] | Temperature difference between two reference points (delta) [inferred: SCADA field-name convention]  |
| wtc_A21IntTm         | float                                                      | degC [inferred] | Section/cabinet A21 internal temperature sensor [inferred: SCADA field-name convention]              |
| wtc_GenAvgTm (2023+) | float                                                      | degC [inferred] | Generator average temperature [inferred: SCADA field-name convention]                                |
| wtc_TrafoTMa (2023+) | float                                                      | degC [inferred] | Transformer temperature (Trafo) [inferred: SCADA field-name convention]                              |
| wtc_InvUpTmp (2023+) | float                                                      | degC [inferred] | Inverter temperature (Inv, upper) [inferred: SCADA field-name convention (low confidence)]           |

Column-count arithmetic: 2020-2022 = 2 keys + 31 signals x 4 stats = 126. 2023-2024 = 2 keys +
34 signals x 4 stats = 138.

## 3. Issues and peculiarities

- Column count changes across years. January files of 2020, 2021 and 2022 each have 126 columns;
  January 2023 and January 2024 each have 138. The increase of 12 columns is exactly three new
  signals x four suffixes: `wtc_GenAvgTm`, `wtc_InvUpTmp`, `wtc_TrafoTMa` (each with
  `_min/_max/_mean/_stddev`). These three are absent in 2020-2022 and present from January 2023;
  sampled `_mean` values in January 2023 are populated (e.g. GenAvgTm ~15-22, InvUpTmp ~30-31,
  TrafoTMa ~38-44), so they are live signals, not empty placeholders.
- Irregular header ordering. For the first 18 signals (`wtc_A1ExtTmp` through `wtc_NacelTmp`) the
  header lists all `_min/_max/_mean` triples first (columns 3-56) and then collects all 18
  corresponding `_stddev` columns together afterward (columns 57-74). The remaining signals
  (`wtc_TraOilTF` onward, from column 75) instead follow the interleaved
  `_min/_max/_mean/_stddev` grouping. So `_stddev` is present for every signal, but its column
  position is not adjacent to the matching min/max/mean for that first block.
- Naming mismatch vs reference. The reference documents `wtc_TrafOilT` (Transformer oil
  temperature) and `wtc_TraRoomT` (Transformer room temperature), but the data columns are named
  `wtc_TraOilTF` and `wtc_TraRooTF`. Because the exact manufacturer strings differ, these are
  treated as undocumented here rather than assumed equivalent.
- Reference documents only `_mean`. `Hill_of_Towie_turbine_fields_description.csv` lists the
  `_mean` manufacturer name for each documented signal; the `_min`, `_max` and `_stddev` variants
  in the data are not individually listed. Units (degC) are inferred to apply to all four
  aggregates of a documented signal by extension of the documented `_mean` row.
- Many signals are undocumented. 16 of the 31 base signals in 2020-2022 (and all 3 added in 2023)
  have no matching entry in the reference files (e.g. `wtc_A1ExtTmp`, `wtc_A3LefTmp`,
  `wtc_A3RigTmp`, `wtc_A9IntTmp`, `wtc_A21IntTm`, `wtc_BrkTmpGn`, `wtc_ConvWTmp`,
  `wtc_GFilB1Tm`/`B2`/`B3`, `wtc_ReacUTmp`/`V`/`W`, `wtc_DeltaTmp`); their meaning and unit are
  unknown from the provided documentation.
- Value formatting. `TimeStamp` uses a space (not `T`) between date and time. Numeric columns are
  floats; some appear as whole numbers rendered with a decimal (e.g. `10.0`, `31.0`) while others
  carry long fractional precision (e.g. `10.9864501953125`). Sensor resolution/units are not
  documented for these. No empty (`,,`) fields were seen in the sampled leading rows, but missing
  encoding was not checked over full files (sampling only, per instructions).
- Row counts (January files, incl. header): 2020 = 93,728; 2023 = 93,124; 2024 = 93,486. Broadly
  consistent with 21 turbines x 6 rows/hour x 24 h x 31 days (about 93,744 expected), i.e. close to
  but slightly below full 10-minute coverage.
