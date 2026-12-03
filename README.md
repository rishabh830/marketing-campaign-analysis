# Marketing Campaign Performance Analysis

An end-to-end analysis of 100 marketing campaigns (2023–2024) across six channels: data cleaning in Python, exploratory analysis, SQL, statistical testing and a Power BI dashboard.

**Tools:** Python (pandas, matplotlib, seaborn, SciPy), SQLite, Power BI

## Business questions
1. Which channels and campaign types give the best return on spend?
2. Which campaigns lose money, and where is budget overspent?
3. Are the differences between channels statistically significant?

## Headline results
| Metric | Value |
|---|---|
| Total spend | $1,023,791 |
| Total revenue | $3,568,037 |
| Overall ROI | 248.5% |
| Loss-making campaigns (ROAS < 1) | 8 of 100 |
| Over-budget campaigns | 17 of 100 |

### ROI by channel
| Channel | ROI % | Conv. rate % | CPA |
|---|---|---|---|
| Email | 449.0 | 2.18 | $19.23 |
| Affiliate | 360.9 | 1.89 | $21.09 |
| Paid search | 296.4 | 3.21 | $26.46 |
| Social | 231.5 | 2.16 | $33.54 |
| Video | 98.7 | 3.15 | $54.11 |
| Display | 98.6 | 1.59 | $48.86 |

![ROI by channel](images/01_roi_by_channel.png)

## Key findings
- **Email returns the most per dollar** (449% ROI, lowest CPA) while receiving the smallest share of spend apart from Video.
- **Display and Video underperform**: both are below 100% ROI and account for all 8 loss-making campaigns (Display 6, Video 2).
- **High conversion rate does not mean high ROI.** Video converts at 3.15% but has the highest CPA ($54.11), so it returns less than Email or Affiliate.
- **Campaign type matters less than channel.** Spring Sale and Clearance lead (~352% ROI), Retargeting is lowest (162%), but the difference is not statistically significant.
- **Overspending does not pay off**: over-budget campaigns have about the same ROAS as the rest.

## Statistical tests
| Test | Result | p-value | Conclusion |
|---|---|---|---|
| ROAS across channels (ANOVA / Kruskal-Wallis) | F = 10.50, H = 41.49 | p < 0.001 | Channels differ significantly |
| Email vs Display ROAS (Mann-Whitney U, one-sided) | median 4.54 vs 1.94, U = 271.5 | p < 0.001 | Email significantly higher |
| Spend vs revenue (Pearson / Spearman) | r = 0.58, ρ = 0.66 | p < 0.001 | Moderate positive relationship |
| ROAS across campaign types (Kruskal-Wallis) | H = 8.69 | p = 0.28 | No significant difference |
| Overspent vs not overspent ROAS (Mann-Whitney U) | median 2.98 vs 2.88 | p = 0.81 | No significant difference |

## Recommendations
1. Move budget from Display and Video toward Email and Affiliate, testing in steps (for example 10–20%) to confirm returns hold at higher spend.
2. Review or pause the 8 loss-making campaigns, starting with Display Clearance Q4 2023 (−46.5% ROI).
3. Enforce budget caps: overspending added cost without improving ROAS.
4. For Video, focus on lowering CPA (targeting, creative) rather than raising conversion rate.

## Dashboard
Built in Power BI: KPI cards, ROI by channel and campaign type, quarterly spend vs revenue trend, a spend-vs-revenue scatter, and a drill-down page with slicers for channel, campaign type and year. Build steps and DAX measures are in [`dashboard/`](dashboard/).

![Power BI dashboard](images/07_powerbi_dashboard.png)

## Project structure
```
Data/            raw CSV, cleaned CSV, SQLite database
Notebooks/       01_cleaning, 02_eda, 03_sql_analysis, 04_stats_tests, 05_ab_test
sql/queries.sql  8 business queries (aggregations, window functions, CTE, subquery)
images/          charts from the EDA
dashboard/       Power BI file, PDF export, DAX measures, build guide
```

## How to run
```bash
pip install pandas numpy matplotlib seaborn scipy
cd Notebooks
python 01_cleaning.py
python 02_eda.py
python 03_sql_analysis.py
python 04_stats_tests.py
```

## Limitations
- 100 campaigns is a small sample; per-channel groups have about 16 campaigns each.
- Revenue is attributed as reported in the dataset; the attribution model is unknown.
- The dataset is synthetic, so the findings demonstrate the method rather than real market results.
