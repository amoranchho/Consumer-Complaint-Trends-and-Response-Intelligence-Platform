# Bank of America consumer complaint analysis (CFPB, 2017–2023)
AnalystLab Africa, Track: Data Analytics.

## Contents
- `scripts/01_clean.py`: reproducible cleaning (raw file untouched) → `output/Consumer_Complaints_cleaned.csv`, `output/cleaning_log.json`
- `scripts/02_kpis.py`: all 12 KPIs → `output/kpi_*.csv`, `output/kpi_summary.json`
- `sql/kpi_queries.sql`: same KPIs in SQL (tested in SQLite; matches Python)
- `docs/data_quality_documentation.md`: checks and cleaning decisions
- `docs/kpi_definitions_and_insights.md`: KPI definitions, 7 insights, 4 recommendations
- `docs/powerbi_dax_and_dashboard_spec.md`: DAX measures and 4-page dashboard layout

## Run
```
python3 scripts/01_clean.py Consumer_Complaints.xlsx output
python3 scripts/02_kpis.py output/Consumer_Complaints_cleaned.csv output
```
Requires pandas and openpyxl.

## Key rules
- Blank `Timely response?` = In progress, never "No"; excluded from the % denominator and reported separately.
- Forwarding interval = CFPB forwarding time, not company response time.
- 2023 is a partial year (to 28 Aug); use like-for-like periods for trends.
- A complaint is not proof of misconduct.
