"""Do road freight prices rise when diesel gets more expensive?"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Load the data: one row per quarter (three months)
data = pd.read_csv("data.csv")

# 2. Percentage change on the same quarter a year earlier (4 rows back)
data["diesel_change"] = data["diesel"].pct_change(4) * 100
data["freight_change"] = data["freight"].pct_change(4) * 100
data = data.dropna()  # the first year has nothing to compare with

# 3. How closely do the two move together? (-1 to 1)
correlation = data["diesel_change"].corr(data["freight_change"])

# 4. Line of best fit: freight_change = slope * diesel_change + intercept
slope, intercept = np.polyfit(data["diesel_change"], data["freight_change"], 1)

print(f"Quarters compared: {len(data)} ({data['quarter'].iloc[0]} to {data['quarter'].iloc[-1]})")
print(f"Correlation: {correlation:.2f}")
print(f"Slope: {slope:.3f}")
print(f"A 10% rise in diesel goes with freight prices about {slope * 10:.1f} points higher")

# 5. Draw two charts
fig, (left, right) = plt.subplots(1, 2, figsize=(11, 4))

left.plot(data["quarter"], data["diesel_change"], label="Diesel")
left.plot(data["quarter"], data["freight_change"], label="Road freight")
left.set_xticks(range(0, len(data), 12))
left.set_xticklabels(data["quarter"].iloc[::12], rotation=45)
left.set_title("Yearly price change (%)")
left.legend()

right.scatter(data["diesel_change"], data["freight_change"], s=15)
x = np.array([data["diesel_change"].min(), data["diesel_change"].max()])
right.plot(x, slope * x + intercept, color="black")
right.set_xlabel("Diesel change (%)")
right.set_ylabel("Freight change (%)")
right.set_title("Each dot is one quarter")

plt.tight_layout()
plt.savefig("chart.png", dpi=150)
