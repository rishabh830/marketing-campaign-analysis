import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
df = pd.read_csv("../data/marketing_campaigns_clean.csv", parse_dates=["start_date", "end_date"])

def save(name):
    plt.tight_layout()
    plt.savefig(f"../images/{name}.png", dpi=150)
    plt.close()

# Channel summary
ch = df.groupby("channel").agg(spend=("spend","sum"), revenue=("revenue","sum"),
        conversions=("conversions","sum"), clicks=("clicks","sum"))
ch["roi_pct"] = (ch.revenue - ch.spend) / ch.spend * 100
ch["conv_rate_pct"] = ch.conversions / ch.clicks * 100
ch["cpa"] = ch.spend / ch.conversions
ch = ch.sort_values("roi_pct", ascending=False)

# 1. ROI by channel
plt.figure(figsize=(8,5))
sns.barplot(x=ch.index, y=ch.roi_pct, color="#2a6f97")
plt.title("ROI by Channel (%)"); plt.ylabel("ROI %"); plt.xlabel("")
save("01_roi_by_channel")

# 2. Spend vs revenue
plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x="spend", y="revenue", hue="channel", s=70)
plt.title("Spend vs Revenue by Campaign")
save("02_spend_vs_revenue")

# 3. ROAS distribution by channel
plt.figure(figsize=(8,5))
sns.boxplot(data=df, x="channel", y="roas", order=ch.index, color="#a9d6e5")
plt.axhline(1, color="red", ls="--", label="Break-even (ROAS=1)")
plt.title("ROAS Distribution by Channel"); plt.legend(); plt.xlabel("")
save("03_roas_boxplot")

# 4. Campaign type ROI
ct = df.groupby("campaign_type").agg(spend=("spend","sum"), revenue=("revenue","sum"))
ct["roi_pct"] = (ct.revenue - ct.spend) / ct.spend * 100
ct = ct.sort_values("roi_pct", ascending=False)
plt.figure(figsize=(9,5))
sns.barplot(x=ct.roi_pct, y=ct.index, color="#468faf")
plt.title("ROI by Campaign Type (%)"); plt.xlabel("ROI %"); plt.ylabel("")
save("04_roi_by_campaign_type")

# 5. Quarterly trend
q = df.groupby("quarter").agg(spend=("spend","sum"), revenue=("revenue","sum")).sort_index()
plt.figure(figsize=(10,5))
plt.plot(q.index, q.revenue, marker="o", label="Revenue")
plt.plot(q.index, q.spend, marker="o", label="Spend")
plt.xticks(rotation=45); plt.legend(); plt.title("Quarterly Spend vs Revenue")
save("05_quarterly_trend")

# 6. Conversion rate vs ROI by channel
plt.figure(figsize=(8,5))
sns.scatterplot(x=ch.conv_rate_pct, y=ch.roi_pct, s=150)
for n, r in ch.iterrows():
    plt.annotate(n, (r.conv_rate_pct, r.roi_pct), xytext=(6,6), textcoords="offset points")
plt.xlabel("Conversion rate %"); plt.ylabel("ROI %")
plt.title("Conversion Rate vs ROI by Channel")
save("06_conversion_vs_roi")

# Printed findings
print("CHANNEL:\n", ch.round(2).to_string())
print("\nCAMPAIGN TYPE ROI:\n", ct.round(1).to_string())
print("\nTOP 5 CAMPAIGNS BY ROI:\n", df.nlargest(5,"roi_pct")[["campaign_name","channel","roi_pct"]].round(1).to_string(index=False))
print("\nBOTTOM 5 CAMPAIGNS BY ROI:\n", df.nsmallest(5,"roi_pct")[["campaign_name","channel","roi_pct"]].round(1).to_string(index=False))
print("\nLoss-making by channel:\n", df[df.loss_making].channel.value_counts().to_string())
print("\nOverspent by channel:\n", df[df.overspent].channel.value_counts().to_string())
print("\nCorrelation spend-revenue:", round(df.spend.corr(df.revenue),2))
print("Total spend:", round(df.spend.sum()), "Total revenue:", round(df.revenue.sum()), "Overall ROI %:", round((df.revenue.sum()-df.spend.sum())/df.spend.sum()*100,1))
