"""KPI calculations. Usage: python 02_kpis.py <cleaned.csv> <outdir>"""
import sys, json, pandas as pd
d = pd.read_csv(sys.argv[1], parse_dates=['Date submitted','Date received']); out=sys.argv[2]
T=len(d); k={}
k['1_total']=T
yr=d.groupby('Year').size().rename('complaints').to_frame()
yr['yoy_change']=yr.complaints.diff(); yr['yoy_pct']=(yr.complaints.pct_change()*100).round(1)
yr.to_csv(f'{out}/kpi_annual_yoy.csv')
d.groupby('Year-Month').size().rename('complaints').to_csv(f'{out}/kpi_monthly.csv')
d.groupby(['Year','Quarter']).size().rename('complaints').to_csv(f'{out}/kpi_quarterly.csv')
p=d['Product'].value_counts().rename('complaints').to_frame(); p['pct_of_total']=(p.complaints/T*100).round(2); p.to_csv(f'{out}/kpi_product.csv')
d['Issue'].value_counts().rename('complaints').to_csv(f'{out}/kpi_issue.csv')
d.groupby(['Product','Sub-product (clean)']).size().rename('complaints').sort_values(ascending=False).to_csv(f'{out}/kpi_subproduct.csv')
d.groupby(['Issue','Sub-issue (clean)']).size().rename('complaints').sort_values(ascending=False).to_csv(f'{out}/kpi_subissue.csv')
d.groupby(['Product','Issue']).size().rename('complaints').sort_values(ascending=False).to_csv(f'{out}/kpi_product_issue.csv')
r=d['Company response to consumer'].value_counts().rename('complaints').to_frame(); r['pct']=(r.complaints/T*100).round(2); r.to_csv(f'{out}/kpi_response.csv')
d['Public response (clean)'].value_counts().rename('complaints').to_csv(f'{out}/kpi_public_response.csv')
v=d[d['Timely response valid']]
k['9_timely_yes']=int((v['Timely response?']=='Yes').sum()); k['9_timely_no']=int((v['Timely response?']=='No').sum())
k['9_denominator']=len(v); k['9_timely_pct']=round(k['9_timely_yes']/len(v)*100,2)
k['9_excluded_blank']=int((~d['Timely response valid']).sum())
k['10_in_progress']=int(d['Is in progress'].sum())
g=d['Forwarding interval (days)']
k['11_fwd_mean']=round(g.mean(),3); k['11_fwd_median']=float(g.median()); k['fwd_max']=int(g.max())
k['fwd_pct_same_day']=round((g==0).mean()*100,1); k['fwd_p90']=float(g.quantile(.9)); k['fwd_p95']=float(g.quantile(.95)); k['fwd_p99']=float(g.quantile(.99))
k['fwd_pct_over_7']=round((g>7).mean()*100,2); k['fwd_pct_over_30']=round((g>30).mean()*100,2)
fp=d.groupby('Product')['Forwarding interval (days)'].agg(['count','mean','median','max',lambda s:(s>25).mean()*100]).round(2); fp.columns=['n','mean','median','max','pct_over_25d']; fp.sort_values('mean',ascending=False).to_csv(f'{out}/kpi_forwarding_by_product.csv')
fy=d.groupby('Year')['Forwarding interval (days)'].agg(['mean','median','max']).round(2); fy.to_csv(f'{out}/kpi_forwarding_by_year.csv')
bins=pd.cut(g,[-1,0,1,3,7,14,30,10**4],labels=['0','1','2-3','4-7','8-14','15-30','>30']); bins.value_counts().sort_index().rename('complaints').to_csv(f'{out}/kpi_forwarding_distribution.csv')
t=d.groupby('Year').apply(lambda x: pd.Series({'timely_pct':round((x[x['Timely response valid']]['Timely response?']=='Yes').mean()*100,2),
   'monetary_relief_pct':round((x['Company response to consumer']=='Closed with monetary relief').mean()*100,2),
   'non_monetary_pct':round((x['Company response to consumer']=='Closed with non-monetary relief').mean()*100,2),
   'explanation_pct':round((x['Company response to consumer']=='Closed with explanation').mean()*100,2),
   'in_progress':int(x['Is in progress'].sum())}),include_groups=False); t.to_csv(f'{out}/kpi_response_by_year.csv')
pt=d[d['Timely response valid']].groupby('Product')['Timely response?'].apply(lambda s:round((s=='Yes').mean()*100,2)).rename('timely_pct'); pt.to_csv(f'{out}/kpi_timely_by_product.csv')
d.groupby(['Product','Year']).size().unstack(fill_value=0).to_csv(f'{out}/kpi_product_by_year.csv')
d['Submitted via'].value_counts().to_csv(f'{out}/kpi_channel.csv')
d['State'].value_counts().head(10).to_csv(f'{out}/kpi_top_states.csv')
json.dump(k,open(f'{out}/kpi_summary.json','w'),indent=2)
for f in ['summary']: print(json.dumps(k,indent=1))
for n in ['annual_yoy','product','response','response_by_year','timely_by_product','forwarding_by_product','forwarding_by_year','forwarding_distribution','channel','top_states','public_response']:
    print('\n',n); print(pd.read_csv(f'{out}/kpi_{n}.csv').to_string(index=False))
print(pd.read_csv(f'{out}/kpi_issue.csv').head(10).to_string(index=False))
print(pd.read_csv(f'{out}/kpi_product_issue.csv').head(10).to_string(index=False))
print(pd.read_csv(f'{out}/kpi_product_by_year.csv').to_string(index=False))
