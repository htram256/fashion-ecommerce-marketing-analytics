from audit import *
import pyodbc,sys
db=pyodbc.connect('DRIVER={ODBC Driver 17 for SQL Server};SERVER='+os.getenv('STYLE_SQL',r'.\MSSQLSERVER01')+';Trusted_Connection=yes;DATABASE=tempdb')
cur=db.cursor()
def sql(file,code):
    write('sql/'+file+'.sql',code)
    cur.execute(code)
def results():
    while True:
        if cur.description:
            yield pd.DataFrame.from_records(cur.fetchall(),columns=[a[0] for a in cur.description])
        if not cur.nextset(): break
def check(a,b,keys):
    assert len(a)==len(b)
    np.testing.assert_allclose(a[keys].astype(float),b[keys].astype(float),rtol=1e-9,equal_nan=True)
sql('01_create_staging','SET NOCOUNT ON;\nCREATE TABLE #raw (\n'+',\n'.join('['+k+'] nvarchar(255)' for k in r)+");\n"+r"""-- Python binds CSV rows here. Standalone SQL Server 2017+ users can uncomment and edit the server path.
-- BULK INSERT #raw FROM 'C:\data\StyleViet_2024_Campaign_Dataset.csv' WITH (FORMAT='CSV', FIRSTROW=2, CODEPAGE='65001', ROWTERMINATOR='0x0a');
""")
cur.executemany('INSERT INTO #raw VALUES ('+','.join('?'*35)+')',r.astype(object).where(r.notna(),None).values.tolist())
sql('02_data_quality_audit','SELECT\n'+',\n'.join(f"TRY_CONVERT({t},NULLIF(LTRIM(RTRIM([{k}])), '')"+(',101' if t=='date' else '')+f') [{k}]' for k,t in types.items())+"""
INTO #typed FROM #raw;
SELECT campaign_id,COUNT(*) n FROM #typed GROUP BY campaign_id HAVING COUNT(*)>1;
SELECT campaign_id FROM #typed WHERE start_date IS NULL OR end_date IS NULL OR DATEDIFF(day,start_date,end_date)<>duration_days OR spend_vnd IS NULL OR conversions>clicks OR clicks>impressions OR reach>impressions OR spend_vnd<0 OR revenue_vnd<0 OR (channel<>'Google Ads' AND google_quality_score IS NOT NULL) OR (channel<>'Facebook Ads' AND fb_relevance_score IS NOT NULL);
SELECT channel,status,COUNT(*) n FROM #typed GROUP BY channel,status;
""")
dup,missing,groups=results()
assert dup.empty and len(missing)==4
formula=lambda agg:',\n'.join(f'1e0*{m}*{agg}({base[a]})/NULLIF({agg}({base[b]}),0) [{k}]' for k,(a,b,m) in metrics.items())
sql('03_data_cleaning','SELECT '+','.join('['+k+']' for k in x if k not in metrics)+',\n'+formula('')+"""
INTO #clean FROM #typed WHERE spend_vnd>=0 AND revenue_vnd>=0 AND impressions>=clicks AND clicks>=conversions AND conversions>=0 AND budget_vnd>=0 AND end_date>=start_date;
CREATE UNIQUE INDEX campaign_key ON #clean(campaign_id);
SELECT * FROM #clean ORDER BY campaign_id;
""")
keys=base+list(metrics)
check(next(results()),x.sort_values('campaign_id'),keys)
dims=['overall','month','quarter']+cats
def query(k):
    g='' if k=='overall' else f' GROUP BY {k}'
    q='SELECT '+(k+', ' if g else '')+'COUNT(*) campaigns, '+','.join(f'SUM({b}) {b}' for b in base)+',\n'+formula('SUM')+', SUM(revenue_vnd)*1e0/SUM(SUM(revenue_vnd)) OVER() revenue_share FROM #clean'+g
    if k in ('month','quarter'):
        q='SELECT *, '+','.join(f'{b}*1e0/NULLIF(LAG({b}) OVER(ORDER BY {k}),0)-1 {b}_growth' for b in ['spend_vnd','revenue_vnd','ROAS'])+' FROM (\n'+q+') t'
    return q+';'
sql('04_descriptive_analysis','\n\n'.join(map(query,dims)))
tables={}
for k,z in zip(dims,results()):
    p=ratios(x.groupby(k if k!='overall' else lambda i:'all')[base].sum())
    if k in ('month','quarter'):
        for b in ['spend_vnd','revenue_vnd','ROAS']: p[b+'_growth']=p[b].pct_change()
    if k!='overall': z=z.set_index(k).loc[p.index]
    check(z,p,list(p))
    assert z.campaigns.sum()==146 and np.isclose(z.revenue_share.sum(),1)
    tables[k]=z
    save(z.reset_index(),k)
    print(k,z[['campaigns','ROAS']].round(3).T.to_string() if k!='quarter' else z.T.to_string())
assert len(tables)==len(dims)
if 'eda' in sys.argv: sys.exit()
exec(Path('diagnose.py').read_text(encoding='utf8'))
