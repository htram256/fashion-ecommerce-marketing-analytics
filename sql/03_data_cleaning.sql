SELECT [campaign_id],[campaign_name],[channel],[campaign_type],[ad_format],[objective],[target_age],[target_gender],[product_category],[start_date],[end_date],[duration_days],[month],[quarter],[status],[budget_vnd],[spend_vnd],[impressions],[reach],[frequency],[clicks],[conversions],[revenue_vnd],[google_quality_score],[fb_relevance_score],
1e0*100*(clicks)/NULLIF((impressions),0) [CTR],
1e0*100*(conversions)/NULLIF((clicks),0) [CVR],
1e0*1*(spend_vnd)/NULLIF((clicks),0) [CPC],
1e0*1*(spend_vnd)/NULLIF((conversions),0) [CPA],
1e0*1000*(spend_vnd)/NULLIF((impressions),0) [CPM],
1e0*1*(revenue_vnd)/NULLIF((spend_vnd),0) [ROAS],
1e0*1*(revenue_vnd)/NULLIF((conversions),0) [AOV],
1e0*100*(spend_vnd)/NULLIF((budget_vnd),0) [Utilization],
1e0*1*(revenue_vnd)/NULLIF((clicks),0) [RPC]
INTO #clean FROM #typed WHERE spend_vnd>=0 AND revenue_vnd>=0 AND impressions>=clicks AND clicks>=conversions AND conversions>=0 AND budget_vnd>=0 AND end_date>=start_date;
CREATE UNIQUE INDEX campaign_key ON #clean(campaign_id);
SELECT * FROM #clean ORDER BY campaign_id;
