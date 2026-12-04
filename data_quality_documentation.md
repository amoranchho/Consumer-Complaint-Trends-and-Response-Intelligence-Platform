# Data-quality documentation

Source: `Consumer_Complaints.xlsx`, sheet `Data`, 62,516 rows × 12 columns. The raw file is never modified; `scripts/01_clean.py` reads it and writes a separate cleaned CSV.

| # | Check | Result | Decision |
|---|---|---|---|
| 1 | Structure and types | 12 columns; 2 date columns parsed as dates, Complaint ID integer, the rest text | None needed |
| 2 | Complaint ID unique | Yes, 62,516 distinct values | Confirmed as primary key |
| 3 | Duplicate records | 0 exact duplicates | None |
| 4 | Missing: Sub-product | 7 rows (all Checking or savings account, credit-reporting-type issues) | Recoded "Not provided", rows kept |
| 5 | Missing: Sub-issue | 10,858 rows (17.4%) | Not every issue has sub-issues; recoded "Not provided" |
| 6 | Missing: Company public response | 2,175 rows (3.5%). Includes all 1,494 In progress and all 8 "Closed" rows | Recoded "Not provided"; means no public response was recorded, not an assumed answer |
| 7 | Missing: Timely response? | 1,494 rows, **all** are "In progress" (2023-05-12 to 2023-08-28) | Kept as blank/"In progress / not yet assessed", never "No"; excluded from the timely % denominator and reported separately |
| 8 | Date validity | 0 unparseable; range 2017-05-01 to 2023-08-28 in both columns | None |
| 9 | Date logic | 0 rows where Date received < Date submitted | Interval = Date received − Date submitted, range 0–275 days |
| 10 | Categorical standardisation | Whitespace trimmed; no case/spelling variants found. 9 products, 76 issues, 158 sub-issues, 51 states (incl. DC) | Added short product labels for display |
| 11 | Channel labels | "Web Referral" (90) and "Referral" (10,766) both appear | Left as supplied; their relationship is not documented in the dictionary |
| 12 | Unusual values | Forwarding interval: 79.4% are 0 days, p99 = 25 days, max 275 | Flag intervals > p99 (623 rows); retained, not treated as errors |
| 13 | "Closed" response (8 rows) | Distinct from "Closed with explanation/…"; all have Timely = No and no public response; 6 distinct dates mostly in 2023 | Kept as its own category, not merged |
| 14 | Dictionary typo | "oossible" in Sub-issue description | Cosmetic, no action |

Derived fields: Year, Quarter, Month, Year-Month (from Date submitted), Forwarding interval (days), Timely response valid, Is in progress, Long interval flag, clean label columns.

Validation: row counts reconcile (62,516 raw = cleaned); the SQL queries in `sql/kpi_queries.sql` were run in SQLite and reproduce the Python KPI values.
