# Run via analysis.py, after diagnose.py has prepared the campaign-type totals.
# A point is one percentage point of TOTAL spend, not of Awareness spend.
# The historical ROAS of each type is held constant (a sensitivity test, not a forecast).
types = tables['campaign_type'][['spend_vnd', 'ROAS']].copy()
total_spend = float(x.spend_vnd.sum())
baseline_revenue = float(x.revenue_vnd.sum())
rows = []

for points in (0, 5, 10):
    y = types.copy()
    y['spend_vnd'] = y['spend_vnd'].astype(float)
    y['current_spend_vnd'] = y['spend_vnd']
    delta = total_spend * points / 100
    y.loc['Awareness', 'spend_vnd'] -= delta
    y.loc['Retargeting', 'spend_vnd'] += delta
    y['estimated'] = y.spend_vnd * y.ROAS
    y['scenario'] = points
    assert np.isclose(y.spend_vnd.sum(), total_spend) and y.spend_vnd.min() >= 0
    rows.append(y.reset_index())

detail = pd.concat(rows, ignore_index=True)
save(detail, 'allocations')
sc = detail.groupby('scenario')[['spend_vnd', 'estimated']].sum()
sc['shifted_spend_vnd'] = sc.index * total_spend / 100
sc['ROAS'] = sc.estimated / sc.spend_vnd
sc['difference'] = sc.estimated - baseline_revenue
assert abs(sc.loc[0, 'difference']) < .01
save(sc.reset_index(), 'scenarios')
print(sc.to_string())

# Match the report: review conversion-oriented and Reach campaigns separately.
below = matrix[matrix.ROAS < 3]
for name, group in [('conversion_review', below[below.objective != 'Reach']),
                    ('reach_review', below[below.objective == 'Reach'])]:
    save(group.sort_values(['spend_vnd', 'campaign_id'], ascending=[False, True]).head(5),
         name)
