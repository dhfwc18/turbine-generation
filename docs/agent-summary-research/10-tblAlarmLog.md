# tblAlarmLog

## 1. Summary

tblAlarmLog is an event log, not a periodic 10-minute table: per `Hill_of_Towie_tables_description.csv`
it is the "Log of stopping and non-stopping events/alarms". Each row records a single alarm/event
interval for one turbine (station), delimited by a start time (TimeOn) and an end time (TimeOff),
together with the numeric Alarmcode that identifies the event. The natural key is the combination of
StationNr, Alarmcode and TimeOn (one alarm occurrence per turbine at a given start time). This table
is directly relevant to downtime and curtailment analysis because it captures when a turbine entered
and left specific stop/alarm states, which can be joined to the 10-minute production tables by
station and time window.

## 2. Fields

| Field     | Observed type                                                                     | Unit                 | Definition / source                                                                                                                                                                             |
| --------- | --------------------------------------------------------------------------------- | -------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| TimeOn    | Timestamp string, format `YYYY-MM-DD HH:MM:SS` (e.g. `2020-01-13 06:33:36`)       | timestamp [inferred] | Start time of the alarm/event interval (event begins). [inferred: field-name convention; general SCADA event-log domain knowledge; table described as an event log in `tables_description.csv`] |
| TimeOff   | Timestamp string, same format; may be blank                                       | timestamp [inferred] | End time of the alarm/event interval; blank when the event has no recorded end (open/ongoing at export). [inferred: field-name convention; general SCADA event-log domain knowledge]            |
| StationNr | Integer (observed 2304510-2304530 range; e.g. 2304525, 2304526, 2304527, 2304528) | Station identifier   | Turbine/station identifier; maps to a turbine (StationNr 2304510-2304530 correspond to T01-T21 per `turbine_metadata`). [inferred: field-name convention; general SCADA domain knowledge]       |
| Alarmcode | Integer (e.g. 20, 25, 127, 50346)                                                 | Alarm code           | Numeric alarm/event code. Codes are described in `Hill_of_Towie_alarms_description.csv`, which lists each code with a text Description and a "Stopping" flag (0 = non-stopping, 1 = stopping).  |

Alarmcode links to `Hill_of_Towie_alarms_description.csv`. That reference has three columns: `Alarm Code`,
`Description`, and `Stopping`. It documents only a small subset of codes (12 rows: 20, 25, 102, 1005,
3130, 8000, 8210, 8230, 8234, 8235, 8236, 10105); the "Stopping" flag distinguishes stopping (1)
from non-stopping (0) events, consistent with the table description covering both event types.

## 3. Issues and peculiarities

- Schema is stable across all sampled years: the header `TimeOn,TimeOff,StationNr,Alarmcode` (4
  columns) is identical for the January files of 2020, 2021, 2022, 2023 and 2024.
- Blank TimeOff is common and expected: in the January 2024 sample every observed row has an empty
  TimeOff, and January 2020 mixes filled and empty values (rows 4-6). A blank TimeOff indicates no
  recorded end time (open/ongoing event at export). Downstream logic must handle empty TimeOff
  rather than assuming a closed interval.
- Because rows represent per-station intervals and a station can raise multiple alarm codes,
  intervals for a given turbine can overlap in time (e.g. a code 127 and a code 25 active in the
  same window). Overlap is not documented and should be treated as possible when computing downtime.
- Timestamp format is `YYYY-MM-DD HH:MM:SS` (seconds resolution), unlike the 10-minute grid of the
  periodic SCADA tables; events occur at arbitrary times within a month.
- StationNr domain observed in samples is limited (2304525-2304528) but the documented mapping range
  is 2304510-2304530 (T01-T21). No station-level completeness check was performed across the full files.
- The alarm reference is only partial: many codes seen in the data (e.g. 127, 46, 50346) are not
  present among the 12 documented codes in `Hill_of_Towie_alarms_description.csv`, so most Alarmcode
  values cannot be resolved to a documented meaning. Treat unlisted codes as "Not documented in
  reference files".
- Event volume is substantial and varies by month/year: January 2020 has 20,480 lines and January 2024
  has 36,675 lines (including the header row), i.e. roughly twenty to thirty-plus thousand events
  per month in these samples.
