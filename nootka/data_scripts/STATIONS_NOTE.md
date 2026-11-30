# ECCC station coverage note — Vancouver International Airport

Prepared: 2026-11-22 21:19 MST (UTC-0700)

This note describes which Environment and Climate Change Canada (ECCC) stations
were used for daily climate data covering 1990-01-01 to 2026-11-22
(the download date; later dates do not exist yet), and where the two station
records meet.

Source of station identifiers: ECCC *Station Inventory EN.csv*,
Modified Date: 2026-11-17 16:31 MST (UTC-0700) (source stamp: 2026-11-17 23:31 UTC). Downloaded from:

https://collaboration.cmc.ec.gc.ca/cmc/climate/Get_More_Data_Plus_de_donnees/Station%20Inventory%20EN.csv

Daily files were retrieved from the official bulk CSV endpoint
(`climate.weather.gc.ca`, `bulk_data_e.html`, `format=csv`, `timeframe=2`).
A browser-like User-Agent and the parameters `Month=1&Day=1&submit=Download+Data`
were required; requests without those parameters returned the historical-data
HTML search page rather than a CSV.

Station IDs are an internal ECCC index and, as the inventory itself warns, may
change without notice. Climate IDs are the stable identifiers and should be
preferred in citations.

## Stations used

### 1. Older station — VANCOUVER INT'L A

| Item | Value |
|------|-------|
| Station name (inventory) | VANCOUVER INT'L A |
| Climate ID | 1108447 |
| Station ID (verified in inventory) | 889 |
| Province | BRITISH COLUMBIA |
| Latitude, longitude (inventory) | 49.2, -123.18 |
| Elevation | 4.3 m |
| TC ID | YVR |
| Inventory first / last year | 1937 / 2013 |
| Daily (DLY) first / last year | 1937.0 / 2013.0 |

File: `vancouver_intl_a_1108447_station889_daily_1990-2013.csv`

- Rows in the combined CSV (calendar 1990-01-01 through 2013-12-31): 8766
- First / last row date: 1990-01-01 to 2013-12-31
- First / last date with a value in max temperature, min temperature or total precipitation: 1990-01-01 to 2013-06-12
- The 202 rows from 2013-06-13 to 2013-12-31 are blank. The station's last observation is 2013-06-12; those later rows are the rest of the 2013 calendar file, not additional operating days.

Missing-value counts (value column blank or non-numeric) and quality-flag counts
for the three requested variables. The first table is the whole CSV, including the
blank tail after the station closed. The second table is the operating window only
(1990-01-01 to 2013-06-12).

| Variable | Column name | Rows (full CSV) | Value missing | Flag = M | All flags present |
|----------|-------------|----------------:|---------------|----------|-------------------|
| Max temperature | Max Temp (°C) | 8766 | 233 | 8 | M=8 |
| Min temperature | Min Temp (°C) | 8766 | 233 | 8 | M=8 |
| Total precipitation | Total Precip (mm) | 8766 | 229 | 4 | T=584, M=4 |

| Variable | Rows (operating window) | Value missing in window | Days with none of the three variables |
|----------|------------------------:|------------------------:|--------------------------------------:|
| Max temperature | 8564 | 31 | — |
| Min temperature | 8564 | 31 | — |
| Total precipitation | 8564 | 27 | — |
| Any of the three | 8564 | — | 27 |

All other columns returned by ECCC (for example mean temperature, rain, snow,
degree days, flags) were kept.

### 2. Newer station — VANCOUVER INTL A

| Item | Value |
|------|-------|
| Station name (inventory) | VANCOUVER INTL A |
| Climate ID | 1108395 |
| Station ID (verified in inventory) | 51442 |
| Province | BRITISH COLUMBIA |
| Latitude, longitude (inventory) | 49.19, -123.18 |
| Elevation | 4.3 m |
| TC ID | YVR |
| WMO ID | 71892.0 |
| Inventory first / last year | 2013 / 2026 |
| Daily (DLY) first / last year | 2013.0 / 2026.0 |

File: `vancouver_intl_a_1108395_station51442_daily_2013-2026.csv`

- Rows in the combined CSV (calendar 2013-01-01 through 2026-11-22): 5074
- First / last row date: 2013-01-01 to 2026-11-22
- First / last date with a value in max temperature, min temperature or total precipitation: 2013-06-13 to 2026-11-21
- The 163 rows from 2013-01-01 to 2013-06-12 are blank (before this station starts). The 1 row for 2026-11-22 (the download date) is also blank; the last observation available at download was 2026-11-21.

| Variable | Column name | Rows (full CSV) | Value missing | Flag = M | All flags present |
|----------|-------------|----------------:|---------------|----------|-------------------|
| Max temperature | Max Temp (°C) | 5074 | 256 | 85 | M=85, E=7 |
| Min temperature | Min Temp (°C) | 5074 | 249 | 78 | M=78, E=14 |
| Total precipitation | Total Precip (mm) | 5074 | 203 | 32 | T=337, M=32, E=3 |

| Variable | Rows (operating window, 2013-06-13 to 2026-11-21) | Value missing in window | Days with none of the three variables |
|----------|--------------------------------------------------:|------------------------:|--------------------------------------:|
| Max temperature | 4910 | 92 | — |
| Min temperature | 4910 | 85 | — |
| Total precipitation | 4910 | 39 | — |
| Any of the three | 4910 | — | 12 |

All other columns returned by ECCC were kept. Use the operating-window dates
above as the usable record for each station.

## Overlap, handover and gaps

The two stations are not a single continuous instrument. A join across 2013
should be treated as a station change, not as one homogeneous series.

The handover itself is clean and adjacent:
the older station's last day with observations is **2013-06-12**, and the
newer station's first day with observations is **2013-06-13**. There is no
calendar day with observations in both files.

Inventory coordinates in packed DMS (more precise than the two-decimal
degree columns) are:

- Older station (1108447): 49°11'42.000" N, 123°10'55.000" W (4.3 m)
- Newer station (1108395): 49°11'41.000" N, 123°11'02.000" W (4.3 m)

That is roughly 145 m apart (about 31 m in latitude and 141 m in longitude).

- Overlap (calendar days with at least one of max temp, min temp or total
  precipitation present in **both** station files): none.
- Calendar days from 1990-01-01 to 2026-11-22 with **no** observation
  of those three variables in either station: 40 day(s). Most are scattered
  single days in 1992–1993 (and a four-day run in December 1995) on the older
  station, plus a few days on the newer station in 2013 and 2024–2026.
  2026-11-22 is the download date and did not yet have a daily observation.

Missing-day runs:

- 1992-12-05 (1 day)
- 1992-12-12 (1 day)
- 1992-12-18 (1 day)
- 1992-12-27 (1 day)
- 1993-01-03 to 1993-01-04 (2 days)
- 1993-01-20 (1 day)
- 1993-02-19 (1 day)
- 1993-02-21 (1 day)
- 1993-03-08 (1 day)
- 1993-04-19 (1 day)
- 1993-05-14 (1 day)
- 1993-05-29 (1 day)
- 1993-06-03 (1 day)
- 1993-06-24 (1 day)
- 1993-07-14 (1 day)
- 1993-07-18 (1 day)
- 1993-07-23 (1 day)
- 1993-08-21 (1 day)
- 1993-09-05 (1 day)
- 1993-10-17 (1 day)
- 1993-12-04 (1 day)
- 1993-12-31 (1 day)
- 1995-12-01 to 1995-12-04 (4 days)
- 2013-06-19 (1 day)
- 2013-06-23 (1 day)
- 2013-08-17 to 2013-08-18 (2 days)
- 2013-09-22 (1 day)
- 2013-10-08 (1 day)
- 2013-10-18 (1 day)
- 2024-03-05 (1 day)
- 2025-06-29 (1 day)
- 2025-07-14 (1 day)
- 2025-09-17 (1 day)
- 2026-03-04 (1 day)
- 2026-11-22 (1 day)

A third inventory row, VANCOUVER INT'L HWOS (Climate ID 1108425, Station ID 52218), exists for 2014 only. It was not downloaded and was not used as a substitute.

ECCC quality flags commonly include M (missing), E (estimated) and T (trace, precipitation). Consult ECCC documentation when using flagged values.
