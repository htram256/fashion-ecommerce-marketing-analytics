mixdims=['channel','campaign_type','objective','product_category']
sql('05_diagnostic_analysis',"""
SELECT *,CASE WHEN spend_vnd>=med THEN 'High' ELSE 'Low' END + ' spend / '+CASE WHEN ROAS>=3 THEN 'High' ELSE 'Low' END+' ROAS' quadrant,
3*spend_vnd-revenue_vnd gap_vnd
INTO #matrix FROM (SELECT *,PERCENTILE_CONT(0.5) WITHIN GROUP(ORDER BY spend_vnd) OVER() med FROM #clean) a;
SELECT * FROM #matrix ORDER BY gap_vnd DESC;
SELECT quarter,quadrant,COUNT(*) campaigns,SUM(spend_vnd) spend, SUM(revenue_vnd) sales FROM #matrix GROUP BY quarter,quadrant;
""" + '\nUNION ALL\n'.join(f"""SELECT '{k}' dimension,{k} segment,quarter,SUM(spend_vnd) spend,
SUM(spend_vnd)*1e0/SUM(SUM(spend_vnd)) OVER(PARTITION BY quarter) weight,
SUM(revenue_vnd)*1e0/NULLIF(SUM(spend_vnd),0) efficiency FROM #clean GROUP BY {k},quarter""" for k in mixdims)+';')
matrix,quad,mix=results()
med=x.spend_vnd.median()
assert matrix.med.eq(med).all()
save(matrix,'matrix')
save(quad,'quadrants')
save(mix,'mix')
save(matrix.nlargest(10,'ROAS'),'leaders')
save(matrix[matrix.ROAS<3],'below_target')
q=tables['quarter']
effects={}
for k,z in mix.groupby('dimension'):
    t=z.pivot(index='segment',columns='quarter',values=['weight','efficiency'])
    w,e=t.weight.fillna(0),t.efficiency
    effect=((w.Q3-w.Q2)*e.Q2.fillna(e.Q3)).sum()
    within=(w.Q3*(e.Q3-e.Q2)).sum()
    assert np.isclose(effect+within,q.ROAS.Q3-q.ROAS.Q2)
    effects[k]=effect
    print(k,round(effect,4),round(within,4))
    if k in ('channel','campaign_type'): print(t.round(3).to_string())
sql('06_data_validation',"""IF (SELECT COUNT(*) FROM #clean)<>146 THROW 51000,'Check scope',1;
SELECT COUNT(*) n, SUM(spend_vnd) spend, SUM(revenue_vnd) sales,
SUM(CASE WHEN ROAS<3 THEN spend_vnd ELSE 0 END)*1e0/SUM(spend_vnd) below_share FROM #clean;
SELECT c.campaign_id,t.roas reported,c.ROAS corrected FROM #clean c JOIN #typed t ON t.campaign_id=c.campaign_id WHERE t.roas IS NULL OR ABS(t.roas-c.ROAS)>0.005;
""")
tot,errors=results()
assert len(errors)==8 and np.isclose(tot.below_share.iloc[0],x.loc[x.ROAS<3,'spend_vnd'].sum()/x.spend_vnd.sum())
print(tot,errors,med)
print(matrix.query("quarter=='Q3'")[['campaign_id','objective','spend_vnd','ROAS']].head())
print(tables['channel'][['spend_vnd','revenue_vnd','ROAS']])
if Path('scenario.py').exists(): exec(Path('scenario.py').read_text(encoding='utf8'))
