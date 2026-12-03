# Step 7: Power BI dashboard build guide

## 1. Load the data
1. Install **Power BI Desktop** from the Microsoft Store.
2. **Home → Get data → Text/CSV** → `Data/marketing_campaigns_clean.csv` → **Transform Data** (not Load).
3. In Power Query, check column types:
   - `start_date`, `end_date` → **Date**
   - `overspent`, `loss_making` → **True/False**
   - `year` → **Whole number**, `quarter` → **Text**
   - `budget`, `spend`, `revenue`, `profit`, `cpa`, `roas`, `ctr`, `roi_pct` etc. → **Decimal number**
4. **Close & Apply**.

## 2. Add the measures
**Modeling → New measure**, paste each measure from [dax_measures.txt](dax_measures.txt) one at a time, and set the formatting listed at the bottom of that file.

## 3. Page 1 – "Campaign Performance Overview"
Canvas 16:9. Layout (top to bottom):

| Row | Visual | Fields |
|---|---|---|
| Title | Text box | "Marketing Campaign Performance 2023–2024" |
| KPI row | 6 × **Card** | Total Spend, Total Revenue, ROI %, Total ROAS, Conversion Rate %, Overall CPA |
| Left middle | **Clustered bar chart** – ROI by Channel | Y: `channel`, X: `ROI %`, sort descending |
| Right middle | **Line chart** – Quarterly Spend vs Revenue | X: `quarter` (sort ascending), Y: Total Revenue, Total Spend |
| Left bottom | **Scatter chart** – Spend vs Revenue | X: `spend` (Don't summarize), Y: `revenue` (Don't summarize), Legend: `channel`, Values/Details: `campaign_id` |
| Right bottom | **Bar chart** – ROI by Campaign Type | Y: `campaign_type`, X: `ROI %` |
| Side panel | 3 × **Slicer** | `channel`, `campaign_type`, `year` |

Tip: on the ROI-by-channel bar, Format → Bars → Color → **fx** → Rules: if `ROI %` < 1.5 (150%) red, else blue — highlights Display and Video.

## 4. Page 2 – "Campaign Drill-down"
| Visual | Fields |
|---|---|
| **Table** | campaign_name, channel, Total Spend, Total Revenue, ROI %, Total ROAS, Overall CPA – conditional formatting **Data bars** on ROI % |
| **Card** ×2 | Loss-Making Campaigns, Overspent Campaigns |
| **Stacked column** – Loss-making by channel | X: `channel`, Y: Campaigns, Legend: `loss_making` |
| **Matrix** – Channel × Quarter | Rows: `channel`, Columns: `quarter`, Values: ROI % (Background color scale) |

## 5. Check your numbers (no filters applied)
These must match the Python output from `02_eda.py`:

| KPI | Expected |
|---|---|
| Total Spend | $1,023,791 |
| Total Revenue | $3,568,037 |
| ROI % | 248.5% |
| Total ROAS | 3.49 |
| Conversion Rate % | 2.21% |
| Overall CPA | $29.74 |
| Campaigns | 100 |
| Loss-Making Campaigns | 8 (Display 6, Video 2) |
| Overspent Campaigns | 17 |

ROI by channel: Email 449.0%, Affiliate 360.9%, Paid search 296.4%, Social 231.5%, Video 98.7%, Display 98.6%.

## 6. Finish and export
1. **View → Themes** – pick one clean theme and keep it on both pages.
2. Save as `dashboard/marketing_dashboard.pbix`.
3. **File → Export → Export to PDF** → `dashboard/marketing_dashboard.pdf`.
4. Screenshot page 1 → `images/07_powerbi_dashboard.png` (used in the README).
