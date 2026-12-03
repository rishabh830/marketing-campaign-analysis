import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_csv("../data/marketing_campaigns_clean.csv")

print("=" * 60)
print("TEST 1: Does ROAS differ between channels?")
print("=" * 60)
groups = [g["roas"].values for _, g in df.groupby("channel")]
f, p_anova = stats.f_oneway(*groups)
h, p_kw = stats.kruskal(*groups)
print(f"ANOVA:          F = {f:.2f}, p = {p_anova:.4f}")
print(f"Kruskal-Wallis: H = {h:.2f}, p = {p_kw:.4f}")
print("Result:", "Significant difference between channels (p < 0.05)"
      if p_kw < 0.05 else "No significant difference (p >= 0.05)")

print("\n" + "=" * 60)
print("TEST 2: Email vs Display ROAS (Mann-Whitney U)")
print("=" * 60)
e = df.loc[df.channel == "Email", "roas"]
d = df.loc[df.channel == "Display", "roas"]
u, p_u = stats.mannwhitneyu(e, d, alternative="greater")
print(f"Median ROAS: Email {e.median():.2f} vs Display {d.median():.2f}")
print(f"U = {u:.1f}, p = {p_u:.5f}")

print("\n" + "=" * 60)
print("TEST 3: Spend vs Revenue correlation")
print("=" * 60)
r, p_r = stats.pearsonr(df.spend, df.revenue)
rho, p_s = stats.spearmanr(df.spend, df.revenue)
print(f"Pearson r = {r:.2f} (p = {p_r:.5f}) | Spearman rho = {rho:.2f} (p = {p_s:.5f})")

print("\n" + "=" * 60)
print("TEST 4: Does ROAS differ by campaign type?")
print("=" * 60)
g2 = [g["roas"].values for _, g in df.groupby("campaign_type")]
h2, p2 = stats.kruskal(*g2)
print(f"Kruskal-Wallis: H = {h2:.2f}, p = {p2:.4f}")

print("\n" + "=" * 60)
print("TEST 5: Do overspent campaigns have different ROAS?")
print("=" * 60)
o = df.loc[df.overspent, "roas"]; n = df.loc[~df.overspent, "roas"]
t, p_t = stats.mannwhitneyu(o, n, alternative="two-sided")
print(f"Median ROAS overspent {o.median():.2f} vs not overspent {n.median():.2f} | p = {p_t:.4f}")
