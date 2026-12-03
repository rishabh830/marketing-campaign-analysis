# Draws a preview of the planned Power BI Page 1 layout using the real data.
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

df = pd.read_csv("../Data/marketing_campaigns_clean.csv")
BG, CARD, TEXT, MUTED = "#F3F2F1", "#FFFFFF", "#252423", "#605E5C"
BLUE, RED, ORANGE = "#118DFF", "#D64550", "#E66C37"

spend, rev = df.spend.sum(), df.revenue.sum()
kpis = [("Total Spend", f"${spend/1e6:.2f}M"), ("Total Revenue", f"${rev/1e6:.2f}M"),
        ("ROI %", f"{(rev-spend)/spend*100:.1f}%"), ("Total ROAS", f"{rev/spend:.2f}"),
        ("Conversion Rate %", f"{df.conversions.sum()/df.clicks.sum()*100:.2f}%"),
        ("Overall CPA", f"${spend/df.conversions.sum():.2f}")]

def roi(g):
    a = df.groupby(g).agg(s=("spend", "sum"), r=("revenue", "sum"))
    return ((a.r - a.s) / a.s * 100).sort_values()

fig = plt.figure(figsize=(16, 9), dpi=120, facecolor=BG)

def panel(x, y, w, h):
    fig.patches.append(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.004",
                                      transform=fig.transFigure, fc=CARD, ec="#E1DFDD", lw=1))

def style(ax, title):
    ax.set_title(title, loc="left", fontsize=11, color=TEXT, fontweight="bold", pad=8)
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#C8C6C4"); ax.spines["bottom"].set_color("#C8C6C4")
    ax.tick_params(colors=MUTED, labelsize=8.5)

# Title
fig.text(0.015, 0.955, "Marketing Campaign Performance 2023–2024", fontsize=20,
         fontweight="bold", color=TEXT, va="center")
fig.text(0.985, 0.955, "100 campaigns · 6 channels", fontsize=10, color=MUTED, ha="right", va="center")

# Slicers (left column)
x0, lw = 0.015, 0.13
for i, (name, items) in enumerate([("channel", sorted(df.channel.unique())),
                                   ("campaign_type", sorted(df.campaign_type.unique())),
                                   ("year", sorted(df.year.unique()))]):
    h = 0.04 + 0.028 * len(items)
    top = [0.905, 0.66, 0.31][i]
    panel(x0, top - h, lw, h)
    fig.text(x0 + 0.008, top - 0.022, name, fontsize=10, fontweight="bold", color=TEXT)
    for j, it in enumerate(items):
        yy = top - 0.05 - j * 0.028
        fig.patches.append(FancyBboxPatch((x0 + 0.009, yy - 0.006), 0.009, 0.014, boxstyle="square,pad=0",
                                          transform=fig.transFigure, fc="white", ec=MUTED, lw=0.8))
        fig.text(x0 + 0.024, yy, str(it), fontsize=8.5, color=TEXT, va="center")

# KPI cards
cx, cw, gap = 0.155, 0.1335, 0.0055
for i, (lab, val) in enumerate(kpis):
    x = cx + i * (cw + gap)
    panel(x, 0.77, cw, 0.135)
    fig.text(x + cw / 2, 0.855, val, fontsize=22, fontweight="bold", color=TEXT, ha="center", va="center")
    fig.text(x + cw / 2, 0.795, lab, fontsize=9.5, color=MUTED, ha="center", va="center")

# Chart grid
gx, gw, gh = 0.155, 0.4115, 0.335
cells = [(gx, 0.41), (gx + gw + 0.006, 0.41), (gx, 0.02), (gx + gw + 0.006, 0.02)]
for x, y in cells: panel(x, y, gw, gh + 0.01)
axes = [fig.add_axes([x + 0.075, y + 0.045, gw - 0.095, gh - 0.075]) for x, y in cells]
for a in axes:
    a.set_zorder(5); a.patch.set_alpha(0)
axes[1].set_position([cells[1][0] + 0.045, cells[1][1] + 0.06, gw - 0.065, gh - 0.09])
axes[3].set_position([cells[3][0] + 0.05, cells[3][1] + 0.05, gw - 0.07, gh - 0.08])

# 1. ROI by channel
r = roi("channel")
ax = axes[0]
ax.barh(r.index, r.values, color=[RED if v < 150 else BLUE for v in r.values], height=0.65)
for i, v in enumerate(r.values): ax.text(v + 6, i, f"{v:.1f}%", va="center", fontsize=8.5, color=TEXT)
ax.set_xlim(0, r.max() * 1.18); style(ax, "ROI by Channel")

# 2. Quarterly trend
q = df.groupby("quarter").agg(Revenue=("revenue", "sum"), Spend=("spend", "sum")).sort_index()
ax = axes[1]
ax.plot(q.index, q.Revenue / 1e3, marker="o", color=BLUE, lw=2, label="Total Revenue")
ax.plot(q.index, q.Spend / 1e3, marker="o", color=ORANGE, lw=2, label="Total Spend")
ax.set_ylabel("$ thousands", fontsize=8.5, color=MUTED)
ax.legend(frameon=False, fontsize=8.5, loc="upper right"); style(ax, "Quarterly Spend vs Revenue")

# 3. ROI by campaign type
r = roi("campaign_type")
ax = axes[2]
ax.barh(r.index, r.values, color=BLUE, height=0.65)
for i, v in enumerate(r.values): ax.text(v + 5, i, f"{v:.1f}%", va="center", fontsize=8.5, color=TEXT)
ax.set_xlim(0, r.max() * 1.18); style(ax, "ROI by Campaign Type")

# 4. Scatter
ax = axes[3]
pal = ["#118DFF", "#12239E", "#E66C37", "#6B007B", "#E044A7", "#744EC2"]
for c, (name, g) in zip(pal, df.groupby("channel")):
    ax.scatter(g.spend / 1e3, g.revenue / 1e3, s=28, color=c, label=name, alpha=0.85)
ax.set_xlabel("Spend ($K)", fontsize=8.5, color=MUTED); ax.set_ylabel("Revenue ($K)", fontsize=8.5, color=MUTED)
ax.legend(frameon=False, fontsize=7.5, ncol=3, loc="upper left"); style(ax, "Spend vs Revenue by Campaign")

fig.savefig("dashboard_mockup.png", facecolor=BG)
print("saved")
