**English** | [Tiếng Việt](README.vi.md)

# StyleViet | Fashion E-commerce Marketing Analytics

![SQL Server](https://img.shields.io/badge/SQL%20Server-CC2927?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white) ![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black) ![DAX](https://img.shields.io/badge/DAX-7C3AED?style=for-the-badge)

An analysis of StyleViet's 2024 advertising performance, focusing on channel efficiency, campaign conversion and budget allocation.

[Download Power BI](powerbi/StyleViet.pbix?raw=true) · [SQL scripts](sql/) · [Python analysis](analysis.py) · [Dataset source](https://madzynguyen.com/marketing-campaign-analysis-guidebook-pt-1/)

## Table of Contents

- [Project Overview](#project-overview)
- [Dataset & Methodology](#dataset--methodology)
- [Marketing Overview](#1-marketing-overview)
- [Campaign & Audience Analysis](#2-campaign--audience-analysis)
- [Budget Optimization](#3-budget-optimization)

## Project Overview

| Ad spend | Attributed revenue | ROAS | Conversions | CPA |
|---:|---:|---:|---:|---:|
| VND 5.63B | VND 11.83B | 2.10× | 26,265 | VND 214,279 |

**Business questions**

- Which advertising channels and product categories perform best?
- Why did Q3 spend rise faster than revenue?
- How should existing advertising spend be reallocated?

## Dataset & Methodology

**Source:** [StyleViet 2024 – The Future Analyst](https://madzynguyen.com/marketing-campaign-analysis-guidebook-pt-1/). An educational case-study dataset developed from Vietnamese fashion e-commerce benchmarks, covering 150 campaigns, 35 fields, four channels and 12 launch months.

- 146 campaigns had measured performance; four with missing performance data were excluded. Four campaigns with spend and zero conversions were retained.
- Recalculated KPIs from base fields, corrected four reported ROAS discrepancies and checked dates, funnel counts and platform-specific fields.
- **SQL Server:** staging, data cleaning, KPI aggregation, period comparisons and campaign ranking.
- **Python:** source audit, independent reconciliation, mix decomposition and budget scenarios.
- **Power BI & DAX:** three interactive dashboard pages with filters, campaign review and scenario comparison.

ROAS = revenue / spend; CTR = clicks / impressions; CVR = conversions / clicks; CPC = spend / clicks; CPA = spend / conversions. Ratios use aggregate totals. A campaign's results are grouped by launch date.

## 1. Marketing Overview

![Marketing Overview](dashboard/overview-2024.png)

**Key findings**

- Google Ads achieved **3.05× ROAS**, while Facebook Ads accounted for **56.7% of spend** but returned only **1.75×**.
- Q4 contributed **49.72% of annual revenue** with ROAS of 4.62×.
- Shoes achieved 4.28× ROAS; dresses generated 28.65% of sales at 3.05×. Accessories returned only 0.85×.

**Recommendations**

- Pilot a controlled shift from Facebook to Google; monitor blended ROAS, marginal ROAS and CPA.
- Prioritize testing shoes and dresses after checking available sizes, margins and returns. Prepare inventory for peak demand, but validate seasonality before extending the pattern to later years.

## 2. Campaign & Audience Analysis

![Campaign & Audience Analysis](dashboard/audience-2024.png)

| Launch quarter | Clicks | Conversions | CTR | CVR | CPC (VND) | CPA (VND) | ROAS |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2 | 708,158 | 4,326 | 2.54% | 0.611% | 1,717 | 281,125 | 1.51× |
| Q3 | 1,540,724 | 5,781 | 3.08% | 0.375% | 1,280 | 341,229 | 1.16× |
| Q4 | 1,059,803 | 11,708 | 3.33% | 1.105% | 1,200 | 108,658 | 4.62× |

**Key findings**

- Q3 spend rose 62.2% versus Q2, but revenue rose only 24.2%. Cheaper clicks did not translate into cheaper orders: CVR fell and CPA rose.
- Channel mix contributed +0.093× ROAS, but within-channel efficiency declined by 0.447×. Facebook ROAS fell from 1.69× to 0.715×.
- Retargeting returned 5.98× across 31 campaigns. The 45+ all-gender audience reached 1.159% CVR, but only across three campaigns.

**Recommendations**

- Reconcile purchase tracking; test mobile product pages and earlier shipping-fee visibility. Track add-to-cart, checkout completion, CVR and CPA against a control. The available campaign data cannot isolate the cause of the CVR decline.
- Use a holdout and frequency cap before scaling retargeting; repeat the 45+ audience test with matched conditions.

## 3. Budget Optimization

![Budget Optimization](dashboard/budget-2024.png)

Total media spend is held at VND 5.628B. The scenarios shift a percentage of Facebook spend to Google, keeping TikTok and Zalo unchanged and using historical channel ROAS.

| Scenario | Facebook → Google | Estimated revenue | Estimated ROAS | Revenue change |
|---|---:|---:|---:|---:|
| Baseline (0%) | 0 | 11.832B | 2.102× | 0 |
| Conservative (5%) | 159.46M | 12.038B | 2.139× | +206.65M |
| Optimized (10%) | 318.91M | 12.245B | 2.176× | +413.30M |

**Campaign efficiency** (median spend: VND 34.01M; ROAS target: 3×)

| Spend / ROAS | Campaigns | ROAS | Action |
|---|---:|---:|---|
| High / High | 13 | 7.23× | Maintain; scale gradually |
| Low / High | 18 | 5.49× | Test scaling |
| High / Low | 60 | 0.99× | Prioritize review of VND 3.33B spend |
| Low / Low | 55 | 0.95× | Review objectives before pausing |

**Recommendations**

- Start with the 5% transfer and test incremental contribution against a control. Consider 10% only after results support scaling.
- Review high-spend, low-ROAS campaigns first; check assisted conversions before reducing awareness budgets.
- Budget reallocation alone does not reach the 3× target. Improve conversion efficiency alongside the pilot.

These estimates assume stable channel returns, not realized revenue uplift. ROAS measures attributed revenue before operating costs; margin, fulfillment and returns should guide the final decision.
