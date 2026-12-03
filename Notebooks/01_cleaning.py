import pandas as pd
import numpy as np

# 1. Load
df = pd.read_csv("../data/marketing-campaigns-100.csv")
print("Shape:", df.shape)
print("Nulls:\n", df.isna().sum().sum(), "| Duplicates:", df.duplicated().sum())

# 2. Dates
df["start_date"] = pd.to_datetime(df["start_date"])
df["end_date"] = pd.to_datetime(df["end_date"])
print("End before start:", (df["end_date"] < df["start_date"]).sum())

# 3. New metrics
df["campaign_duration_days"] = (df["end_date"] - df["start_date"]).dt.days
df["profit"] = df["revenue"] - df["spend"]
df["roi_pct"] = (df["revenue"] - df["spend"]) / df["spend"] * 100
df["conversion_rate_pct"] = df["conversions"] / df["clicks"] * 100
df["budget_used_pct"] = df["spend"] / df["budget"] * 100
df["overspent"] = df["spend"] > df["budget"]
df["loss_making"] = df["roas"] < 1

# 4. Campaign type from name: "Display - Loyalty - Q3 2023"
parts = df["campaign_name"].str.split(" - ")
df["campaign_type"] = parts.str[1]
df["year"] = df["start_date"].dt.year
df["quarter"] = df["start_date"].dt.to_period("Q").astype(str)

# 5. Validate given metrics vs own calculations
chk = pd.DataFrame({
    "ctr_diff": (df["clicks"]/df["impressions"] - df["ctr"]).abs().max(),
    "cpa_diff": (df["spend"]/df["conversions"] - df["cpa"]).abs().max(),
    "roas_diff": (df["revenue"]/df["spend"] - df["roas"]).abs().max(),
}, index=[0])
print("\nMax difference vs given columns:\n", chk)

# 6. Quick findings
print("\nOverspent campaigns:", df["overspent"].sum())
print("Loss-making campaigns (ROAS<1):", df["loss_making"].sum())
print("Campaign types:", df["campaign_type"].unique().tolist())
ch = df.groupby("channel").agg(
    campaigns=("campaign_id","count"), spend=("spend","sum"), revenue=("revenue","sum"),
    conversions=("conversions","sum"), clicks=("clicks","sum")).assign(
    roi_pct=lambda x: (x.revenue-x.spend)/x.spend*100,
    conv_rate_pct=lambda x: x.conversions/x.clicks*100,
    cpa=lambda x: x.spend/x.conversions).round(2).sort_values("roi_pct", ascending=False)
print("\nChannel summary:\n", ch.to_string())

df.to_csv("../data/marketing_campaigns_clean.csv", index=False)
