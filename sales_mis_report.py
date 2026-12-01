"""
Monthly Sales MIS Report (FY 2024-25)
Reads monthly_sales.csv and prints the tables used in the MIS summary:
target vs achievement, region and category performance, month-on-month growth,
and discount impact.

Run:  python sales_mis_report.py
"""
import pandas as pd

df = pd.read_csv("monthly_sales.csv")
df["achievement_pct"] = (df["revenue_inr"] / df["target_inr"] * 100).round(1)

def lakh(x):
    return round(x / 1e5, 1)

# 1. Overall KPIs
total_rev = df["revenue_inr"].sum()
total_tgt = df["target_inr"].sum()
print("=== Overall KPIs (FY 2024-25) ===")
print(f"Total revenue   : Rs {lakh(total_rev)} lakh")
print(f"Total target    : Rs {lakh(total_tgt)} lakh")
print(f"Achievement     : {total_rev / total_tgt * 100:.1f}%")
print(f"Units sold      : {df['units_sold'].sum():,}")
print(f"Avg discount    : {df['discount_pct'].mean():.1f}%\n")

# 2. Region-wise target vs achievement
region = df.groupby("region")[["revenue_inr", "target_inr"]].sum()
region["achievement_pct"] = (region["revenue_inr"] / region["target_inr"] * 100).round(1)
region["revenue_lakh"] = lakh(region["revenue_inr"])
region["share_pct"] = (region["revenue_inr"] / total_rev * 100).round(1)
print("=== Region performance ===")
print(region.sort_values("revenue_inr", ascending=False)[["revenue_lakh", "share_pct", "achievement_pct"]], "\n")

# 3. Category mix
cat = df.groupby("category")[["revenue_inr", "units_sold"]].sum()
cat["revenue_lakh"] = lakh(cat["revenue_inr"])
cat["share_pct"] = (cat["revenue_inr"] / total_rev * 100).round(1)
print("=== Category mix ===")
print(cat.sort_values("revenue_inr", ascending=False)[["revenue_lakh", "share_pct", "units_sold"]], "\n")

# 4. Monthly trend with MoM growth
month = df.groupby("month")[["revenue_inr", "target_inr"]].sum()
month["revenue_lakh"] = lakh(month["revenue_inr"])
month["mom_growth_pct"] = (month["revenue_inr"].pct_change() * 100).round(1)
month["achievement_pct"] = (month["revenue_inr"] / month["target_inr"] * 100).round(1)
print("=== Monthly trend ===")
print(month[["revenue_lakh", "mom_growth_pct", "achievement_pct"]], "\n")

# 5. Quarter-wise
df["quarter"] = pd.PeriodIndex(df["month"], freq="M").asfreq("Q-MAR").strftime("FY25-Q%q")
q = df.groupby("quarter")["revenue_inr"].sum()
print("=== Quarter revenue (lakh) ===")
print(lakh(q), "\n")

# 6. Exception report: region-category-months below 85% of target
low = df[df["achievement_pct"] < 85]
print("=== Exception report: below 85% of target ===")
print(low.groupby(["region", "category"]).size().sort_values(ascending=False).head(5), "\n")

# 7. Does discount drive volume?
df["disc_band"] = pd.cut(df["discount_pct"], [-1, 4, 8, 20], labels=["0-4%", "4-8%", "8%+"])
print("=== Discount band vs achievement ===")
print(df.groupby("disc_band", observed=True)["achievement_pct"].mean().round(1))
