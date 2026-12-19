IF (SELECT COUNT(*) FROM #clean)<>146 THROW 51000,'Check scope',1;
SELECT COUNT(*) n, SUM(spend_vnd) spend, SUM(revenue_vnd) sales,
SUM(CASE WHEN ROAS<3 THEN spend_vnd ELSE 0 END)*1e0/SUM(spend_vnd) below_share FROM #clean;
SELECT c.campaign_id,t.roas reported,c.ROAS corrected FROM #clean c JOIN #typed t ON t.campaign_id=c.campaign_id WHERE t.roas IS NULL OR ABS(t.roas-c.ROAS)>0.005;
