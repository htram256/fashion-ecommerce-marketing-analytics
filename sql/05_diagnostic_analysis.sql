
SELECT *,CASE WHEN spend_vnd>=med THEN 'High' ELSE 'Low' END + ' spend / '+CASE WHEN ROAS>=3 THEN 'High' ELSE 'Low' END+' ROAS' quadrant,
3*spend_vnd-revenue_vnd gap_vnd
INTO #matrix FROM (SELECT *,PERCENTILE_CONT(0.5) WITHIN GROUP(ORDER BY spend_vnd) OVER() med FROM #clean) a;
SELECT * FROM #matrix ORDER BY gap_vnd DESC;
SELECT quarter,quadrant,COUNT(*) campaigns,SUM(spend_vnd) spend, SUM(revenue_vnd) sales FROM #matrix GROUP BY quarter,quadrant;
SELECT 'channel' dimension,channel segment,quarter,SUM(spend_vnd) spend,
SUM(spend_vnd)*1e0/SUM(SUM(spend_vnd)) OVER(PARTITION BY quarter) weight,
SUM(revenue_vnd)*1e0/NULLIF(SUM(spend_vnd),0) efficiency FROM #clean GROUP BY channel,quarter
UNION ALL
SELECT 'campaign_type' dimension,campaign_type segment,quarter,SUM(spend_vnd) spend,
SUM(spend_vnd)*1e0/SUM(SUM(spend_vnd)) OVER(PARTITION BY quarter) weight,
SUM(revenue_vnd)*1e0/NULLIF(SUM(spend_vnd),0) efficiency FROM #clean GROUP BY campaign_type,quarter
UNION ALL
SELECT 'objective' dimension,objective segment,quarter,SUM(spend_vnd) spend,
SUM(spend_vnd)*1e0/SUM(SUM(spend_vnd)) OVER(PARTITION BY quarter) weight,
SUM(revenue_vnd)*1e0/NULLIF(SUM(spend_vnd),0) efficiency FROM #clean GROUP BY objective,quarter
UNION ALL
SELECT 'product_category' dimension,product_category segment,quarter,SUM(spend_vnd) spend,
SUM(spend_vnd)*1e0/SUM(SUM(spend_vnd)) OVER(PARTITION BY quarter) weight,
SUM(revenue_vnd)*1e0/NULLIF(SUM(spend_vnd),0) efficiency FROM #clean GROUP BY product_category,quarter;