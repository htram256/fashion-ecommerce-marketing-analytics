from pathlib import Path
import pandas as pd, numpy as np, shutil, hashlib
root=Path(__file__).resolve().parent
import os
os.chdir(root)
for folder in 'data/raw data/processed docs dashboard sql powerbi'.split():
    Path(folder).mkdir(parents=True,exist_ok=True)
raw=Path('data/raw/StyleViet_2024_Campaign_Dataset.csv')
if not raw.exists(): shutil.copyfile(Path('..')/raw.name,raw)
def write(name,s): Path(name).write_text(s,encoding='utf8')
def save(d,name): d.to_csv('data/processed/'+name+'.csv',index=False,encoding='utf-8-sig')
r=pd.read_csv(raw,dtype=str)
assert r.shape==(150,35)
d=r.copy()
definitions='Campaign identifier|Display label|Advertising platform|Strategy|Creative format|Optimization goal|Target age band|Target gender|Promoted line|Launch date|End date|Elapsed days|Launch month|Launch quarter|Delivery state|Planned VND|Actual media cost|Spend as % of plan|Ad displays|People reached within campaign|Displays per person|Ad clicks|Clicks per 100 displays|Attributed actions|Actions per 100 clicks|Order value assumption|Attributed sales|Sales per VND spent|Cost per click|Cost per thousand displays|Reported acquisition cost, customer status unknown|Sales per click|Google quality rating|Facebook relevance rating|Optional source annotation'.split('|')
dictionary='# Campaign dictionary\n\nOne row per campaign. Monetary values in VND. Percent fields use percentage points.\n\nField | SQL type | Meaning | Example | Rule | Missing\n---|---|---|---|---|---\n'
types={}
for i,k in enumerate(d):
    v=r[k].str.strip()
    t='nvarchar(255)' if i<9 or i in (12,13,14,34) else 'date' if i in (9,10) else 'decimal(22,6)' if i in (17,20,22,24,27,32,33) else 'bigint'
    types[k]=t
    rule='Optional' if i==34 else 'Unique, required' if i==0 else 'Required, canonical spelling'
    if t=='date':
        v=pd.to_datetime(v,format='%m/%d/%Y')
        rule='US date, end >= start'
    elif not t.startswith('n'):
        v=pd.to_numeric(v)
        assert v.dropna().ge(0).all()
        if t=='bigint': assert (v.dropna()%1==0).all()
        rule='1–10 on corresponding platform only' if i in (32,33) else '0–100' if i in (22,24) else 'Nonnegative when known'
    d[k]=v
    dictionary+=f'{k}|{t}|{definitions[i]}|{v.dropna().iloc[0]}|{rule}|{v.isna().sum()}\n'
write('docs/data_dictionary.md',dictionary)
assert d.campaign_id.is_unique and d.iloc[:,:16].notna().all().all()
assert ((d.end_date-d.start_date).dt.days==d.duration_days).all()
assert (d.start_date.dt.strftime('%Y-%m')==d.month).all() and ('Q'+d.start_date.dt.quarter.astype(str)==d.quarter).all()
cats=list(d.columns[2:9])+['status']
for k in cats: assert d[k].str.casefold().nunique()==r[k].nunique()
for k,ch in [('google_quality_score','Google Ads'),('fb_relevance_score','Facebook Ads')]:
    assert (d[k].notna()==d.channel.eq(ch)).all() and d[k].dropna().between(1,10).all()
base='budget_vnd spend_vnd impressions clicks conversions revenue_vnd'.split()
ok=d[base].notna().all(axis=1)
save(r[~ok],'excluded')
x=d[ok].copy()
assert len(x)==146 and (x.impressions>=x.clicks).all() and (x.clicks>=x.conversions).all() and (x.reach<=x.impressions).all()
metrics=dict(CTR=(3,2,100),CVR=(4,3,100),CPC=(1,3,1),CPA=(1,4,1),CPM=(1,2,1000),ROAS=(5,1,1),AOV=(5,4,1),Utilization=(1,0,100),RPC=(5,3,1))
def ratios(z):
    for k,(a,b,m) in metrics.items(): z[k]=z[base[a]]*m/z[base[b]].replace(0,np.nan)
    return z
ratios(x)
report=f"""# Data quality • StyleViet

Source SHA256 {hashlib.sha256(raw.read_bytes()).hexdigest()}

150 unique IDs, 35 fields. Zero duplicate IDs, invalid numeric/date parses, negative values, period or duration conflicts, normalized label collisions, score applicability errors or inverted observed funnel counts. See dictionary for column completeness. No independent taxonomy supplied.

146 usable campaigns across all statuses including partial delivery. Quarantine four missing performance records ({', '.join(d.loc[~ok,'campaign_id'])}) to preserve unknown outcomes. Four measured zero conversions remain with zero sales and ROAS, undefined CPA and AOV. Blank notes are optional. Scores outside platform are inapplicable. Ignore subjective notes. Never sum reach across campaigns.

Recompute from totals. Compare available values with half the last displayed unit tolerance. CAC comparison tests arithmetic only. New customer counts are unavailable. AOV assumes one order per conversion. Source CVR may reflect pre-rounding estimates. Differences alone cannot establish their origin.

Metric | Outside tolerance | Missing recovered | Undefined after
---|---|---|---
"""
issues=[]
for k,col,n in zip(metrics,'ctr_pct cvr_pct cpc_vnd cac_vnd cpm_vnd roas aov_vnd budget_utilization_pct revenue_per_click'.split(),[2,4,0,0,0,2,0,1,0]):
    bad=(x[k]-x[col]).abs()>0.5*10**-n+1e-8
    report+=f'{k}|{bad.sum()}|{(x[col].isna()&x[k].notna()).sum()}|{x[k].isna().sum()}\n'
    issues.append(pd.DataFrame(dict(id=x.campaign_id,metric=k,reported=x[col],computed=x[k]))[bad|(x[k].isna()!=x[col].isna())])
    if col!='roas': x.drop(columns=col,inplace=True)
x.drop(columns=['roas','notes'],inplace=True)
save(pd.concat(issues),'exceptions')
for k in base+list(metrics):
    l,h=x[k].quantile([.25,.75])
    flags=x[k].notna()&~x[k].between(l-1.5*(h-l),h+1.5*(h-l))
    report+=f'\n{k} • {flags.sum()} IQR flags retained for review (1.5 IQR fences, no evidence of input error).\n'
    if k=='ROAS': save(x[flags],'roas_review')
write('docs/data_quality_report.md',report)
save(x,'campaigns')
print(report.split('Undefined after')[-1],x[base].sum(),x.groupby('quarter')[base].sum())
