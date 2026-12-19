**English** | [Tiếng Việt](README.vi.md)

# StyleViet | Fashion e-commerce marketing analytics

![SQL Server](https://img.shields.io/badge/SQL%20Server-CC2927?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white) ![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black) ![DAX](https://img.shields.io/badge/DAX-7C3AED?style=for-the-badge)

**Where should a fashion seller spend the next advertising đồng?** In this simulated 2024 case, Google Ads returned **3.05×** in attributed sales per đồng spent. Facebook Ads took **56.7%** of spend and returned **1.75×**. A small budget transfer is worth testing, but the larger issue is how efficiently clicks become orders.

[Download the Power BI report](powerbi/StyleViet.pbix?raw=true) · [Explore the SQL analysis](sql/) · [Review the Python workflow](analysis.py)

**Explore:** [📊 Dashboard](#dashboard-preview) · [🛠 SQL analysis](#sql-analysis) · [💡 Key insights](#key-insights) · [🎯 Call to action](#call-to-action) · [📈 Budget simulation](#budget-reallocation-simulation)

## Project Overview

I analyzed campaign-level data for a simulated Vietnamese fashion retailer selling tops, pants, dresses, shoes and accessories. The project connects media buying decisions with product selection, conversion diagnostics and a campaign review queue.

| Measured campaigns | Ad spend | Attributed revenue | Conversions | ROAS | Cost per conversion |
|---:|---:|---:|---:|---:|---:|
| 146 | VND 5.63B | VND 11.83B | 26,265 | 2.10× | VND 214,279 |

## Business Objectives

- Decide which channels and product lines merit a controlled increase in spend.
- Explain why sales failed to keep pace with Q3 traffic.
- Prioritize campaigns for review while respecting their original objectives.
- Estimate the effect of reallocating existing spend before requesting more budget.

## Dataset Overview & Data Quality

The supplied StyleViet educational dataset contains **150 simulated campaigns**, 35 fields, four advertising channels and 12 launch months in 2024. Each row represents one unique campaign.

- **146 campaigns** had measured performance. **Four** lacked delivery and sales data and were excluded from performance calculations. Their outcomes remain unknown.
- Four other campaigns recorded spend and zero conversions. Their zero revenue and ROAS remain in the analysis. CPA and average order value are undefined for those rows.
- I recalculated ratios from base fields, corrected four reported ROAS discrepancies beyond rounding tolerance and checked date order, platform-specific score applicability and the order of funnel counts.
- I retained large observations for review. The snapshot includes active and paused campaigns. Completed campaigns alone returned 1.94×.

The original CSV and third-party guide are omitted because redistribution permission was not verified. The PBIX includes a processed, campaign-level snapshot for interactive review. There are no customer-level records.

## Tools & Technologies

| Tool | Role |
|---|---|
| SQL Server | Typed staging, validation, grouped KPIs, period comparisons and campaign ranking |
| Python, Pandas, NumPy and pyodbc | Source audit, independent reconciliation and scenario calculations |
| Power BI Desktop and DAX | Interactive filters, action matrix, campaign-level gaps and scenario comparison |

## Analytical Methodology

1. **Validate the source.** [Audit rules](audit.py) and [SQL checks](sql/02_data_quality_audit.sql) distinguish missing performance from observed zeros.
2. **Compare cohorts.** [Descriptive SQL](sql/04_descriptive_analysis.sql) groups by launch month and quarter, channel, objective, product and intended audience. Each campaign contributes its entire result to its start cohort. Daily transaction timing is unavailable.
3. **Diagnose changes.** [Diagnostic SQL](sql/05_diagnostic_analysis.sql) and [Python decomposition](diagnose.py) separate shifts in spend shares at Q2 returns from changes in segment returns at Q3 shares. Each segmentation explains the same overall movement, so effects across dimensions cannot be added together.
4. **Test decisions.** [Scenario calculations](scenario.py) hold spend constant. A disconnected plan table changes the proposed allocation without changing historical KPIs.

All aggregate ratios use totals. ROAS divides sales by spend, CTR divides clicks by impressions, CVR divides conversions by clicks, CPC divides spend by clicks and CPA divides spend by conversions. A zero denominator returns a blank. The campaign revenue gap sums positive shortfalls to 3× spend. It is a prioritization measure, not a forecast of recoverable sales.

To reproduce the analysis with authorized source access, place `StyleViet_2024_Campaign_Dataset.csv` in `data/raw/`. Use Python 3.11 with pandas, numpy and pyodbc, ODBC Driver 17 for SQL Server and a Windows-authenticated SQL Server instance. Set `STYLE_SQL` to the instance name and run `python analysis.py`. The workflow executes the six SQL scripts using session-local tables and writes local CSV results. The PBIX can be explored independently.

## SQL Analysis

The following simplified excerpts show how the original SQL Server workflow supports business decisions. They use the session-local `#clean` table created by the cleaning workflow. See the full [descriptive](sql/04_descriptive_analysis.sql) and [diagnostic](sql/05_diagnostic_analysis.sql) scripts.

<details>
<summary><b>01 · Channel performance — where to allocate budget?</b></summary>

```sql
SELECT channel,
       COUNT(*) AS campaigns,
       SUM(spend_vnd) AS spend_vnd,
       SUM(revenue_vnd) AS revenue_vnd,
       1e0 * SUM(revenue_vnd) / NULLIF(SUM(spend_vnd), 0) AS ROAS
FROM #clean
GROUP BY channel;
```

**Insight:** Google Ads achieved 3.05× ROAS versus Facebook Ads at 1.75×, while Facebook accounted for 56.7% of spend.

**Action:** Pilot a 5% transfer of Facebook spend to Google and monitor marginal ROAS, CPA and CVR.

</details>

<details>
<summary><b>02 · Quarterly conversion efficiency — why did Q3 underperform?</b></summary>

```sql
SELECT quarter,
       1e0 * 100 * SUM(conversions) / NULLIF(SUM(clicks), 0) AS CVR,
       1e0 * SUM(spend_vnd) / NULLIF(SUM(clicks), 0) AS CPC,
       1e0 * SUM(spend_vnd) / NULLIF(SUM(conversions), 0) AS CPA,
       1e0 * SUM(revenue_vnd) / NULLIF(SUM(spend_vnd), 0) AS ROAS
FROM #clean
GROUP BY quarter
ORDER BY quarter;
```

**Insight:** Q3 CPC fell from VND 1,717 to 1,280, but CVR declined from 0.611% to 0.375% and CPA increased from VND 281,125 to 341,229.

**Action:** Verify purchase tracking and A/B test mobile product pages; the data does not prove the cause of the decline.

</details>

<details>
<summary><b>03 · Campaign efficiency matrix — which campaigns need review?</b></summary>

```sql
SELECT *,
       CASE WHEN spend_vnd >= med THEN 'High' ELSE 'Low' END
       + ' spend / ' +
       CASE WHEN ROAS >= 3 THEN 'High' ELSE 'Low' END + ' ROAS' AS quadrant,
       3 * spend_vnd - revenue_vnd AS gap_vnd
INTO #matrix
FROM (
    SELECT *, PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY spend_vnd)
              OVER () AS med
    FROM #clean
) a;

SELECT * FROM #matrix ORDER BY gap_vnd DESC;
```

**Insight:** 60 high-spend, low-ROAS campaigns returned 0.99× on VND 3.33B of spend. A positive `gap_vnd` indicates a shortfall against the 3× target.

**Action:** Review these campaigns first, considering their objectives and assisted conversions before changing budgets.

</details>

## Dashboard Preview

Open **StyleViet.pbix** in Power BI Desktop. Ctrl+click the sidebar to navigate. Amounts are in VND. B denotes billions and M denotes millions.

### 01 · Marketing Overview

Compare monthly sales and spend, then filter by channel or product to see which segments clear the 3× target.

![Marketing Overview with launch-month trends, ROAS and product rankings](dashboard/overview-2024.png)

### 02 · Campaign & Audience Analysis

Compare Q2 with Q3, trace impressions through to orders and examine the relationship between spend and return.

![Campaign and audience dashboard with funnel, quarterly metrics and campaign scatter plot](dashboard/audience-2024.png)

### 03 · Budget Optimization

Choose a scenario to update estimated sales, ROAS and spend by channel. The comparison chart retains all three plans. Use the action matrix and the ranked gap table to decide where to investigate first.

![Budget dashboard showing allocation, scenario returns and campaign actions](dashboard/budget-2024.png)

## Key Insights

**Observed in the simulated dataset**

| Launch cohort | Clicks | Conversions | CTR | CVR | CPC (VND) | CPA (VND) | ROAS |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2 | 708,158 | 4,326 | 2.54% | 0.611% | 1,717 | 281,125 | 1.51× |
| Q3 | 1,540,724 | 5,781 | 3.08% | 0.375% | 1,280 | 341,229 | 1.16× |
| Q4 | 1,059,803 | 11,708 | 3.33% | 1.105% | 1,200 | 108,658 | 4.62× |

**Traffic became cheaper, but each order cost more.** Q3 spend grew 62.2% and revenue grew 24.2% versus Q2. Performance campaigns accounted for 611,794 of the 832,566 additional clicks. Their CVR fell from 0.587% to 0.323%. Since CPA equals CPC divided by fractional CVR, the fall in conversion outweighed cheaper clicks.

**Channel mix alone does not explain the decline.** At Q2 returns, the new channel mix contributed +0.093×. Changes within channels contributed −0.447×. Facebook fell from 1.69× to 0.715×. The data supports investigating traffic quality and the store journey, but cannot establish which caused the decline.

**Volume and efficiency favor different products.** Shoes returned 4.28× across 12 measured campaigns. Dresses generated 28.65% of sales at 3.05×. Accessories returned 0.85×, with a 0.538% conversion rate versus 0.941% for shoes.

## Call to Action

Start with two independent tests. Keep the store experience fixed during the channel experiment, and keep traffic sources fixed during the product-page experiment.

| Insight | Call to action | Expected impact | Monitoring KPI |
|---|---|---|---|
| Google returned 3.05× against Facebook’s 1.75× | Transfer 5% of Facebook spend to Google in matched markets | **Simulated** +VND 206.65M at annual scale, subject to a controlled test | Blended ROAS, marginal return, CPA, CVR |
| Performance campaign CVR fell despite higher CTR overall | Verify purchase tracking, then test a mobile page matching the ad and showing delivery fees earlier | More orders per click if page friction is material. Measure against control | Product-view-to-cart rate, checkout completion, CVR |
| Shoes led on return while dresses led on sales share | Check size availability and landed margin, then test the collections at matched spend | Potential growth in fulfilled sales. Validate after returns | Contribution per click, return rate, stockouts |
| Targeting all genders aged 45+ produced 1.159% CVR in only three campaigns | Repeat the age-band test holding product, gender scope and placement fixed | Establish whether the apparent advantage persists | CVR, CPA, audience size |
| Retargeting returned 5.98× across 31 campaigns | Use a holdout and frequency cap before expansion | Identify incremental sales and avoid paying for likely organic purchases | Incremental orders, marginal ROAS, frequency |

## Budget Reallocation Simulation

**Assumption:** total media spend remains **VND 5,628,037,998**. The transfer is a percentage of Facebook spend only. TikTok and Zalo allocations stay unchanged. Estimated revenue is the sum of proposed channel spend multiplied by historical channel ROAS.

| Scenario | Facebook → Google | Estimated revenue | Estimated ROAS | Change vs baseline |
|---|---:|---:|---:|---:|
| Baseline · 0% | 0 | 11.832B | 2.102× | 0 |
| Conservative · 5% | 159.46M | 12.038B | 2.139× | +206.65M |
| Optimized · 10% | 318.91M | 12.245B | 2.176× | +413.30M |

The baseline reproduces measured results. The other rows are sensitivity estimates. **No uplift has been realized or verified.** Even the largest modeled shift falls short of 3×, so allocation alone is unlikely to close the gap under these assumptions.

## Business Recommendations

Use the annual median spend of VND 34,007,407.50 and the management target of 3×. Values equal to the cutoff enter the high group.

| Spend / ROAS | Campaigns | ROAS | Decision |
|---|---:|---:|---|
| High / High | 13 | 7.23× | Maintain and scale in small increments |
| Low / High | 18 | 5.49× | Test scaling before committing more spend |
| High / Low | 60 | 0.99× | Prioritize diagnostics on VND 3.33B of spend |
| Low / Low | 55 | 0.95× | Review and consider pausing only after objective checks |

1. **First week.** Reconcile paid orders with purchase events. Check assisted sales for reach campaigns SV2024-042 and SV2024-119. Audit conversion campaign SV2024-072 separately. A low direct return alone is insufficient grounds to stop awareness advertising.
2. **Pilot.** Define a common attribution window, minimum detectable lift and contribution guardrails. Start with the 5% plan. Compare incremental sales with a control and evaluate margin after fulfillment and returns.
3. **Scale conditionally.** Consider 10% only after the pilot shows credible incremental contribution without unacceptable conversion or CPA deterioration. Prepare inventory before Q4, which accounted for 49.72% of observed sales, and confirm demand before expanding.

## Assumptions & Limitations

- The dataset is simulated. One year of launch cohorts cannot establish recurring seasonality or performance in US and EU stores.
- Conversions are order proxies. New-customer status is unknown. Targeting labels represent intended audiences, not confirmed buyer demographics.
- Revenue is before costs. The 3× threshold is a management target. Break-even depends on margins, returns, shipping and operating costs.
- No session-level events, individual attribution paths or experimental assignments are available. The analysis identifies associations and testable hypotheses.
- Channel returns can decline with scale. The simulation does not estimate saturation, cross-channel effects or diminishing returns.
