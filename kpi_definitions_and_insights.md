# KPI definitions and business insights

Period: 1 May 2017 – 28 Aug 2023. A complaint is a consumer-reported issue, not evidence of misconduct.

## KPI definitions and results
| # | KPI | Definition | Result |
|---|---|---|---|
| 1 | Total complaints | Count of Complaint ID | **62,516** |
| 2 | Annual volume | Count by year of Date submitted | 2017 5,394 · 2018 7,872 · 2019 7,075 · 2020 8,942 · 2021 11,149 · 2022 12,953 · 2023 9,131 (partial) |
| 3 | Monthly volume | Count by Year-Month | `output/kpi_monthly.csv` |
| 4 | By product | Count by Product | 9 products, `output/kpi_product.csv` |
| 5 | By issue | Count by Issue | 76 issues, `output/kpi_issue.csv` |
| 6 | Sub-product / sub-issue | Count by Product×Sub-product, Issue×Sub-issue | `output/kpi_subproduct.csv`, `kpi_subissue.csv` |
| 7 | Product share | Product count ÷ total | Checking/savings 39.69%, Credit/prepaid card 25.91%, Credit reporting 12.33%, Mortgage 10.56% |
| 8 | Response distribution | Count by Company response to consumer | Explanation 65.65%, Monetary relief 23.51%, Non-monetary relief 8.43%, In progress 2.39%, Closed 0.01% |
| 9 | Timely response % | Yes ÷ (Yes + No); blanks excluded | **96.06%** (58,619 / 61,022); 1,494 excluded |
| 10 | In progress | Count of "In progress" | **1,494** |
| 11 | Forwarding interval | Date received − Date submitted (days) | Mean **1.22**, median **0**, max 275 |
| 12 | YoY change | Annual count − prior-year count | +45.9%, −10.1%, +26.4%, +24.7%, +16.2%, −29.5% (2023 partial) |

## Business insights
1. **Volume grew strongly to a 2022 peak; the 2023 "decline" is a partial-year artefact.** Annual volume rose from 5,394 (2017) to 12,953 (2022). 2023 shows −29.5% only because data stop on 28 Aug; comparing Jan–Aug only, 2023 (9,131) is **+9.4%** over 2022 (8,350).
2. **Two products account for two-thirds of complaints.** Checking or savings (39.7%) and credit/prepaid card (25.9%) = 65.6%. "Managing an account" alone is 15,109 complaints (24.2%), all under checking/savings.
3. **Product mix has shifted.** Mortgage complaints fell from 1,248 (2017) to 359 (2023, partial), while money transfer/virtual currency grew from 141 to 1,035 (2022), and its dominant issue is "Fraud or scam" (1,951 complaints).
4. **Timely-response performance dipped sharply in 2021.** Timely % was 99.3–99.9% in 2017–2020 but **89.0% in 2021**; June 2021 alone had 41.6% "No". 1,224 of the 2,403 "No" records are from 2021. The dataset can show this pattern but not its cause.
5. **Relief outcomes.** Roughly a third of complaints (31.9%) closed with monetary or non-monetary relief; monetary-relief share fell to 17.9% in 2023, but 2023 includes 1,494 still In progress, so the 2023 share is not final.
6. **The CFPB forwards almost all complaints immediately.** 79.4% have a 0-day interval, 95% ≤ 5 days. The mean (1.22) is pulled up by a long tail: 3.9% exceed 7 days, 0.7% exceed 30, max 275 days (a 2021 debt-collection complaint). Mortgage has the highest mean among large products (1.86 days).
7. **All In-progress complaints are recent** (submitted 12 May – 28 Aug 2023), consistent with open cases, not a data fault.

## Recommendations
1. **Prioritise root-cause review of checking/savings "Managing an account"** and card "Problem with a purchase shown on your statement" (4,415), the two largest issue-product pairs, since they drive most volume.
2. **Investigate the mid-2021 timeliness breakdown** (June–Dec 2021, 1,224 untimely records) using internal operational data, and set a monitoring alert on monthly Timely % (e.g. below 97%), since the dataset itself cannot explain the cause.
3. **Monitor fraud/scam complaints in money-transfer and virtual-currency services** as the fastest-growing category, and report the metric on a like-for-like period basis (YTD vs YTD) to avoid misreading partial years.
4. **Track the long-interval tail (> 25 days) separately** from the average, and re-run the dashboard once In-progress cases close so 2023 response metrics can be finalised.

## Questions not fully answerable from this data
- Company response/resolution time (only the CFPB forwarding interval exists).
- Why 2021 timeliness dropped, or whether any complaint reflects misconduct.
- Q9 forecasting is outside the Data Analytics track; the monthly series (`output/kpi_monthly.csv`) is ready for it.
