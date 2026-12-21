**English** | [Tiếng Việt](README.vi.md)

# StyleViet | Fashion E-commerce Marketing Analytics

![SQL Server](https://img.shields.io/badge/SQL%20Server-CC2927?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white) ![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black) ![DAX](https://img.shields.io/badge/DAX-7C3AED?style=for-the-badge)

An analysis of advertising performance in 2024: what drove ROAS, why efficiency fell in Q3, and how to test a better allocation of the existing budget.

[Download Power BI](powerbi/StyleViet.pbix?raw=true) · [SQL scripts](sql/) · [Python analysis](analysis.py) · [Dataset source](https://madzynguyen.com/marketing-campaign-analysis-guidebook-pt-1/)

## Table of Contents

- [Project Overview](#project-overview)
- [Dataset & Methodology](#dataset--methodology)
- [Marketing Overview](#1-marketing-overview)
- [Campaign Analysis](#2-campaign-analysis)
- [Budget Optimization](#3-budget-optimization)

## Project Overview

| Ad spend | Attributed revenue | ROAS | Conversions | CPA |
|---:|---:|---:|---:|---:|
| VND 5.63B | VND 11.83B | 2.10× | 26,265 | VND 214,279 |

The interactive report follows three questions: **What happened? Why did performance change? What should we test next?**

## Dataset & Methodology

**Source:** [StyleViet 2024 – The Future Analyst](https://madzynguyen.com/marketing-campaign-analysis-guidebook-pt-1/). Case-study dataset with 150 campaigns, 35 fields and four advertising channels; 146 campaigns have measured performance.

- **SQL Server:** data cleaning, KPI aggregation, quarterly comparisons and campaign ranking.
- **Python:** data quality checks, independent reconciliation, ROAS decomposition and budget simulation.
- **Power BI / DAX:** three interactive pages in Vietnamese with filters and a scenario selector.

ROAS is total attributed revenue divided by total ad spend. Campaigns are grouped by launch month/quarter, not by the date revenue was earned. Four records with missing performance were excluded; measured zero-conversion campaigns were retained.

## 1. Marketing Overview

![Marketing Overview](dashboard/overview-2024.png)

**What happened?** Annual ROAS was **2.10×**, below the 3× target. Only Q4 exceeded the target, reaching 4.62×.

- Google Ads returned 3.05× compared with Facebook Ads at 1.75×.
- Shoes (4.28×) and dresses (3.05×) outperformed accessories (0.85×).
- Retargeting returned 5.98×, compared with Performance at 1.72× and Awareness at 0.43×.

**Action:** Review the Q3 spend mix before increasing the total budget. Prioritize product testing after checking margins, returns and inventory availability.

## 2. Campaign Analysis

![Campaign Analysis](dashboard/audience-2024.png)

**Why did Q3 efficiency fall?** Spend rose 62% from Q2 to Q3, but attributed revenue grew only 24%. ROAS fell from 1.51× to 1.16×.

| Campaign type | Q2 spend share | Q3 spend share | Q2 ROAS | Q3 ROAS |
|---|---:|---:|---:|---:|
| Awareness | 26.1% | 46.1% | 0.56× | 0.30× |
| Performance | 56.5% | 46.2% | 1.28× | 1.51× |
| Retargeting | 17.4% | 7.6% | 3.67× | 4.22× |

Awareness spend increased from VND 317M to 910M while the share of higher-ROAS Retargeting fell. By campaign type, the accounting decomposition attributes **−0.378×** to the mix change and **+0.025×** to within-type efficiency changes. This describes the change; it does not establish causality.

**Action:** Review Awareness coverage goals and test a gradual shift in budget. Check conversion tracking and CVR before scaling.

## 3. Budget Optimization

![Budget Optimization (10-point scenario)](dashboard/budget-2024.png)

**What should we test?** Shift 5 or 10 percentage points of total spend from Awareness to Retargeting, keeping overall spend and the Performance budget unchanged.

| Scenario | Budget shifted (VND) | Estimated revenue (VND) | Estimated ROAS | Estimated revenue change (VND) |
|---|---:|---:|---:|---:|
| Current | 0 | 11.83B | 2.10× | — |
| 5 points | 281.4M | 13.39B | 2.38× | +1.56B |
| 10 points | 562.8M | 14.96B | 2.66× | +3.13B |

The dashboard also separates high-spend campaigns below 3× into conversion-oriented and Reach-objective groups for review.

**Action:** Start with 5 points; review weekly ROAS, CVR, frequency and new audience reach before considering 10 points. Assess Reach campaigns against their coverage goals rather than ROAS alone.

Estimates assume constant historical ROAS by campaign type. Retargeting audiences are limited, so actual gains may be lower. Even the 10-point scenario remains below 3×. Weekly and new-audience measures require additional data.
