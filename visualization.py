import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load dataset
root = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    root / "dataset" / "cleaned" /
    "chennai_all_locations_2025.csv"
)

df["Date"] = pd.to_datetime(df["Date"], format="mixed")

# Output folder
output = root / "analysis_output" / "charts"
output.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

# Diwali data
diwali = df[df["Date"] == "2025-10-20"]

# 1. AQI by Location
plt.figure(figsize=(10, 5))
sns.barplot(data=diwali, x="Location", y="AQI")
plt.title("Diwali 2025 - AQI by Location")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(output / "01_aqi_location.png", dpi=300)
plt.close()

# 2. PM2.5 by Location
plt.figure(figsize=(10, 5))
sns.barplot(data=diwali, x="Location", y="PM2_5")
plt.title("Diwali 2025 - PM2.5 by Location")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(output / "02_pm25_location.png", dpi=300)
plt.close()

# 3. Before, During and After comparison
df["Period"] = df["Date"].apply(
    lambda d: "Before Diwali" if d < pd.Timestamp("2025-10-20")
    else "During Diwali" if d == pd.Timestamp("2025-10-20")
    else "After Diwali"
)

period_order = ["Before Diwali", "During Diwali", "After Diwali"]

period_data = df.groupby("Period", observed=True)["AQI"].mean()
period_data = period_data.reindex(period_order)

plt.figure(figsize=(8, 5))
period_data.plot(kind="bar")
plt.title("Average AQI - Before, During and After Diwali")
plt.ylabel("Average AQI")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(output / "03_diwali_period_comparison.png", dpi=300)
plt.close()

# 4. Daily AQI Trend
plt.figure(figsize=(12, 6))
sns.lineplot(
    data=df,
    x="Date",
    y="AQI",
    hue="Location",
    marker="o"
)
plt.axvline(pd.Timestamp("2025-10-20"), linestyle="--", label="Diwali")
plt.title("Daily AQI Trend Across Chennai Locations")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(output / "04_daily_aqi_trend.png", dpi=300)
plt.close()

print("ALL 4 CHARTS CREATED SUCCESSFULLY!")
print("Saved in:", output)