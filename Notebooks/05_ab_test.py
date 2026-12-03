# A/B test on the Kaggle "Marketing A/B Testing" dataset (faviovaz)
# Save the file as ../data/marketing_AB.csv
import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_csv("../data/marketing_AB.csv")
df.columns = [c.strip().replace(" ", "_") for c in df.columns]
df["converted"] = df["converted"].astype(int)

ad = df[df.test_group == "ad"]["converted"]
psa = df[df.test_group == "psa"]["converted"]
print(f"Ad group: n={len(ad):,}, conversion={ad.mean()*100:.2f}%")
print(f"PSA group: n={len(psa):,}, conversion={psa.mean()*100:.2f}%")

# Two-proportion z-test (H0: no difference, H1: ad converts better)
x1, n1, x2, n2 = ad.sum(), len(ad), psa.sum(), len(psa)
p_pool = (x1 + x2) / (n1 + n2)
se_pool = np.sqrt(p_pool * (1 - p_pool) * (1/n1 + 1/n2))
z = (x1/n1 - x2/n2) / se_pool
p = 1 - stats.norm.cdf(z)   # one-sided
print(f"\nz = {z:.2f}, p-value = {p:.3g}")

# Lift and 95% confidence interval for the difference
p1, p2 = ad.mean(), psa.mean()
diff = p1 - p2
se = np.sqrt(p1*(1-p1)/len(ad) + p2*(1-p2)/len(psa))
print(f"Absolute lift: {diff*100:.2f} percentage points")
print(f"Relative lift: {diff/p2*100:.1f}%")
print(f"95% CI for difference: [{(diff-1.96*se)*100:.2f}, {(diff+1.96*se)*100:.2f}] pp")

# Chi-square as a cross-check
chi2, p_chi, _, _ = stats.chi2_contingency(pd.crosstab(df.test_group, df.converted))
print(f"Chi-square = {chi2:.1f}, p = {p_chi:.3g}")
print("\nConclusion:", "Reject H0: the ad group converts significantly better."
      if p < 0.05 else "Fail to reject H0: no significant difference.")
