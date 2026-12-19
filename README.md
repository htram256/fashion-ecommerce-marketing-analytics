**English** | [Tiếng Việt](README.vi.md)

# StyleViet | Fashion e-commerce marketing analytics

![SQL Server](https://img.shields.io/badge/SQL%20Server-CC2927?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white) ![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black) ![DAX](https://img.shields.io/badge/DAX-7C3AED?style=for-the-badge)

**Where should a fashion seller spend the next advertising đồng?** In this simulated 2024 case, Google Ads returned **3.05×** in attributed sales per đồng spent. Facebook Ads took **56.7%** of spend and returned **1.75×**. A small budget transfer is worth testing, but the larger issue is how efficiently clicks become orders.

[Download the Power BI report](powerbi/StyleViet.pbix?raw=true) · [Explore the SQL analysis](sql/) · [Review the Python workflow](analysis.py)

## Table of Contents

- [Project Overview](#project-overview)
- [Business Objectives](#business-objectives)
- [Dataset Overview & Data Quality](#dataset-overview--data-quality)
- [Tools & Technologies](#tools--technologies)
- [Analytical Methodology](#analytical-methodology)
- [Dashboard Preview](#dashboard-preview)
- [Key Insights](#key-insights)
- [Call to Action](#call-to-action)
- [Budget Reallocation Simulation](#budget-reallocation-simulation)
- [Business Recommendations](#business-recommendations)
- [Assumptions & Limitations](#assumptions--limitations)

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
