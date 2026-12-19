ch=tables['channel'].copy()
rows=[]
for name,f in [('Baseline',0),('Conservative',.05),('Optimized',.10)]:
    y=ch[['spend_vnd','ROAS']].copy()
    delta=y.loc['Facebook Ads','spend_vnd']*f
    y.loc['Facebook Ads','spend_vnd']-=delta
    y.loc['Google Ads','spend_vnd']+=delta
    y['estimated']=y.spend_vnd*y.ROAS
    y['scenario']=name
    assert abs(y.spend_vnd.sum()-x.spend_vnd.sum())<.01 and y.spend_vnd.min()>=0
    rows.append(y.reset_index())
detail=pd.concat(rows)
save(detail,'allocations')
sc=detail.groupby('scenario')[['spend_vnd','estimated']].sum()
sc['ROAS']=sc.estimated/sc.spend_vnd
sc['difference']=sc.estimated-x.revenue_vnd.sum()
assert abs(sc.difference.Baseline)<.01
save(sc.reset_index(),'scenarios')
print(sc.to_string())
big=matrix.query("quarter=='Q3' and spend_vnd>=med and ROAS<3")
print('H6',len(big),big.spend_vnd.sum()/q.spend_vnd.Q3,big.revenue_vnd.sum()/big.spend_vnd.sum(),effects)
print('leader',matrix.nlargest(3,'ROAS').campaign_id.tolist())
print(tables['product_category'].revenue_share)
