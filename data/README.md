# About this data

The University of Maryland Police Department posts a [log of crimes and incidents](https://umpd.umd.edu/statistics-reports/daily-crime-and-incident-logs), with one page for each month.

## `pages/`

Copies of the pages for October and November 2026, saved Dec. 25, 2026, and not changed. You'll practice on these because they stay the same. The live pages don't.

| File | Table rows | Incidents |
|---|---|---|
| `2026-10.html` | 471 | 235 |
| `2026-11.html` | 409 | 204 |

## `finished/`

`incidents_2026-10_to_2026-11.csv` is what a correct scraper gets from those two pages: 439 incidents. **Each row is one incident.** Don't open it until Part 2.

| Column | What it holds |
|---|---|
| `case_number` | The department's number for the incident |
| `occurred` | When it happened, such as `11/01/2026 01:12:00` |
| `reported` | When it was reported, such as `11/01/2026 - 01:12` |
| `type` | The kind of incident |
| `disposition` | Where the case stands |
| `location` | A block, a building, a parking lot or only a street name |

### Before you publish anything from it

- **The log changes after it's posted.** We compared these pages with a copy from Nov. 17. Of the 318 incidents in both, 23 had a new disposition five weeks later. Most went from "Active/Pending" to "Investigation Pending." One had a new `occurred` date.
- **Some incidents show up late.** Our Nov. 17 copy had incidents reported as recently as Nov. 14. But 31 incidents in the finished copy with earlier report dates weren't in it. The oldest was reported on Oct. 23. We don't know why.
- **"October" isn't exactly October.** Four incidents reported on Nov. 1, between midnight and 12:33 a.m., are on the October page. One reported at 12:42 a.m. on Oct. 1 is on the September page. We don't know why.
- **Some years look wrong.** Three incidents have an `occurred` date in 2025 and a `reported` date a year or more later. They could be late reports or typos. Ask before you say which.
- **The page doesn't explain its terms.** 251 of the 439 incidents have the disposition "CBE." Ask the department what it means instead of guessing.
- **An incident isn't always a crime.** The most common type is "Injured/Sick Person."
- **An arrest isn't a conviction.**
