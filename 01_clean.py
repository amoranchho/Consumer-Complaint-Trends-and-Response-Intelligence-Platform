"""Reproducible cleaning. Usage: python 01_clean.py <raw.xlsx> <outdir>. Raw file is never modified."""
import sys, json, pandas as pd
raw, out = sys.argv[1], sys.argv[2]
d = pd.read_excel(raw, sheet_name='Data')
log = {}
log['rows_raw'] = len(d); log['cols_raw'] = d.shape[1]
log['complaint_id_unique'] = bool(d['Complaint ID'].is_unique)
log['exact_duplicate_rows'] = int(d.duplicated().sum())
log['missing_raw'] = {c:int(v) for c,v in d.isna().sum().items() if v}
# text hygiene
for c in d.select_dtypes(include='str').columns:
    d[c] = d[c].astype('string').str.strip()
# dates
for c in ['Date submitted','Date received']:
    d[c] = pd.to_datetime(d[c], errors='coerce')
log['unparseable_dates'] = int(d[['Date submitted','Date received']].isna().sum().sum())
d['Forwarding interval (days)'] = (d['Date received'] - d['Date submitted']).dt.days
log['negative_intervals'] = int((d['Forwarding interval (days)']<0).sum())
# derived time fields (based on Date submitted = CFPB receipt)
d['Year'] = d['Date submitted'].dt.year
d['Quarter'] = d['Date submitted'].dt.quarter
d['Month'] = d['Date submitted'].dt.month
d['Year-Month'] = d['Date submitted'].dt.to_period('M').astype(str)
# missing-value semantics (documented, not dropped)
d['Sub-product (clean)'] = d['Sub-product'].fillna('Not provided')
d['Sub-issue (clean)'] = d['Sub-issue'].fillna('Not provided')
d['Public response (clean)'] = d['Company public response'].fillna('Not provided')
d['Timely response (clean)'] = d['Timely response?'].fillna('In progress / not yet assessed')
d['Timely response valid'] = d['Timely response?'].isin(['Yes','No'])
d['Is in progress'] = d['Company response to consumer'].eq('In progress')
# short label for long product name
d['Product (short)'] = d['Product'].replace({
 'Credit reporting, credit repair services, or other personal consumer reports':'Credit reporting / repair',
 'Money transfer, virtual currency, or money service':'Money transfer / virtual currency',
 'Payday loan, title loan, or personal loan':'Payday / title / personal loan'})
# long-interval flag: Tukey upper fence on the interval
q1,q3 = d['Forwarding interval (days)'].quantile([.25,.75]); iqr=q3-q1
p99 = d['Forwarding interval (days)'].quantile(.99)
d['Long interval flag (>p99)'] = d['Forwarding interval (days)'] > p99
log['long_interval_threshold_days_p99'] = float(p99)
log['long_interval_count'] = int(d['Long interval flag (>p99)'].sum())
d.to_csv(f'{out}/Consumer_Complaints_cleaned.csv', index=False)
json.dump(log, open(f'{out}/cleaning_log.json','w'), indent=2)
print(json.dumps(log, indent=2))
