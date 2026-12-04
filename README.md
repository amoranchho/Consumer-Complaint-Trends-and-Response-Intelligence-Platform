<img width="964" height="549" alt="Screenshot 2026-12-04 162823" src="https://github.com/user-attachments/assets/b052dec9-e473-489e-80b5-1f1d2d88bd42" /># Consumer Complaint Monitoring and Response Dashboard

An end-to-end analytics project on 62,516 consumer complaints about Bank of America (CFPB data, May 2017 to August 2023): data cleaning in Python, KPI logic in SQL, and a Power BI model and dashboard.

Built as part of the AnalystLab Africa Data Analytics track.

> A complaint is a consumer-reported issue. It does not establish misconduct or a regulatory violation, and all findings here are descriptive.

![Dashboard overview](![Uploading Screenshot 2026-12-04 162823.png…])
<!-- Replace with a screenshot of dashboard page 1 -->

## Business questions

1. How have complaint volumes changed from 2017 to 2023?
2. Which products and issues are reported most often, and how do issues differ by product?
3. Which company response categories are recorded most often?
4. What share of complaints has a recorded timely response?
5. How long does the CFPB take to forward a complaint to the company?
6. Have these patterns changed over time?

## Key findings

| Finding | Evidence |
|---|---|
| Volume grew to a 2022 peak | 5,394 complaints in 2017 to 12,953 in 2022 |
| 2023 is a partial year | Data end 28 Aug; Jan to Aug 2023 is +9.4% on Jan to Aug 2022 |
| Two products dominate | Checking/savings (39.7%) and credit/prepaid card (25.9%) = 65.6% |
| Top issue | "Managing an account": 15,109 complaints (24.2%) |
| Product mix is shifting | Mortgage fell from 1,248 (2017) to 774 (2022); money transfer rose from 141 to 1,035 |
| Timeliness dipped in 2021 | 99.3% to 99.9% in 2017 to 2020, then 89.0% in 2021 (June 2021: 41.6% untimely) |
| Overall timely response | 96.06% (58,619 of 61,022 with a Yes/No value) |
| Forwarding is mostly immediate | 79.4% same day; mean 1.22 days, median 0, maximum 275 |

## Data handling rules

- **Blank `Timely response?` is not "No".** All 1,494 blanks are complaints still In progress. They are excluded from the percentage denominator and reported separately.
- **Forwarding interval** is `Date received - Date submitted`. It measures CFPB forwarding time, not how long the company took to respond.
- **Missing sub-product, sub-issue and public response** values are recoded to "Not provided" and kept, not dropped.
- **Long intervals** (above the 99th percentile, 25 days; 623 complaints) are flagged and retained, not removed as errors.
- The original Excel file is never modified.

Full details: [`docs/data_quality_documentation.md`](docs/data_quality_documentation.md).

## Repository structure

```
scripts/
  01_clean.py          Reproducible cleaning pipeline
  02_kpis.py           KPI calculations and summary tables
sql/
  kpi_queries.sql      Same KPIs in SQL (tested in SQLite)
docs/
  data_quality_documentation.md
  kpi_definitions_and_insights.md
  powerbi_dax_and_dashboard_spec.md
  page_kpi_cards.dax
output/                Cleaned dataset and KPI tables
dashboard/             Power BI file (.pbix)
```

## How to run

```bash
pip install pandas openpyxl
python scripts/01_clean.py Consumer_Complaints.xlsx output
python scripts/02_kpis.py output/Consumer_Complaints_cleaned.csv output
```

The raw `Consumer_Complaints.xlsx` is not included; place it in the project root.

## Power BI model

- **Fact table:** cleaned complaints (one row per complaint, `Complaint ID` as key).
- **Calendar table** related to `Date submitted`.
- **Measures** (DAX), including Total Complaints, YoY %, Product Share %, Timely Response %, Excluded From Timely %, In Progress, Average/Median/P90 Forwarding Days and Long Interval Count.
- Measure results were checked against the Python and SQL outputs.

### Dashboard pages

1. **Executive Overview:** total complaints, monthly trend, product distribution, timely response %, average forwarding interval.
2. **Product and Issue Analysis:** products, sub-products, top issues, product-by-issue matrix.
3. **Company Response Analysis:** response categories, timely vs untimely by year, in-progress complaints, public response categories.
4. **Timeline Analysis:** monthly and annual trends, forwarding-interval distribution, interval by product, unusually long intervals.

## Recommendations

1. Review the root causes behind "Managing an account" and card purchase-statement problems, the two largest product-issue pairs.
2. Investigate the mid-2021 timeliness drop with internal operational data and add a monthly timely-response alert.
3. Monitor fraud and scam complaints in money transfer and virtual currency, and report trends on like-for-like periods.
4. Track the long-interval tail separately from the average.

## Limitations

- Company resolution time is not in the data, only the CFPB forwarding interval.
- The data cannot explain why timeliness fell in 2021.
- 2023 is incomplete and includes 1,494 in-progress complaints, so 2023 response metrics are not final.

## Tools

Python (pandas), SQL, Power BI (DAX, Power Query).

## Author

Daniel | Data analyst, Accra, Ghana
[LinkedIn](https://www.linkedin.com/in/) | [Portfolio](https://github.com/amoranchho/Data-analytics-portfolio)
