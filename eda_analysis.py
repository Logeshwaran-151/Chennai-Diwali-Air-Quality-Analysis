from xml.dom.pulldom import PROCESSING_INSTRUCTION

import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]

file_path = (
    project_root / "dataset" / "cleaned" /
    "chennai_all_locations_2025.csv"
)

df = pd.read_csv(file_path)

# Convert Date into datetime format
df["Date"] = pd.to_datetime(
    df["Date"],
    format="mixed"
)
print("Dataset loaded successfully!")
print(df.shape)
print(df["Date"].head())
print("\nDate data type:", df["Date"].dtype)


print("##1:Find the most polluted location on Diwali")
diwali_data = df[
    df["Date"] == "2025-10-20"
]

# Sort locations by AQI
result = diwali_data.sort_values(
    by="AQI",
    ascending=False
)

print("\nDIWALI AQI BY LOCATION")
print(result[["Location", "AQI", "AQI_Remarks"]])

print("Find the highest PM2.5 location")
highest_pm25 = diwali_data.sort_values(
    by="PM2_5",
    ascending=False
)

print("\nHIGHEST PM2.5 ON DIWALI")
print(highest_pm25[["Location", "PM2_5"]])


print("5. Calculate average AQI by location")
location_analysis = df.groupby("Location").agg(
    Average_AQI=("AQI", "mean"),
    Maximum_AQI=("AQI", "max"),
    Average_PM25=("PM2_5", "mean"),
    Average_PM10=("PM10", "mean")
).round(2)

print("\nLOCATION-WISE ANALYSIS")
print(location_analysis)
print("6. Compare before, during and after Diwali")
def classify_period(date):

    if date < pd.Timestamp("2025-10-20"):
        return "Before Diwali"

    elif date == pd.Timestamp("2025-10-20"):
        return "During Diwali"

    else:
        return "After Diwali"


df["Period"] = df["Date"].apply(classify_period)

period_analysis = df.groupby("Period").agg(
    Average_AQI=("AQI", "mean"),
    Average_PM25=("PM2_5", "mean"),
    Average_PM10=("PM10", "mean"),
    Average_SO2=("SO2", "mean"),
    Average_NO2=("NO2", "mean")
).round(2)

print("\nBEFORE / DURING / AFTER DIWALI")
print(period_analysis)
print("Save the analysis results")
output_path = (
    project_root / "analysis_output" /
    "location_analysis.csv"
)

location_analysis.to_csv(output_path)

print("\nAnalysis results saved successfully!")