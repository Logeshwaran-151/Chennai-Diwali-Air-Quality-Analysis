import pandas as pd
from pathlib import Path

# Project folder
project_root = Path(__file__).resolve().parents[1]

# Besant Nagar readings from TNPCB 2025 report
data = {
    "Date": [
        "13-10-2025", "14-10-2025", "15-10-2025",
        "16-10-2025", "17-10-2025", "18-10-2025",
        "19-10-2025", "20-10-2025", "21-10-2025",
        "22-10-2025", "23-10-2025", "24-10-2025",
        "25-10-2025", "26-10-2025", "27-10-2025"
    ],
    "Location": ["Besant Nagar"] * 15,
    "SO2": [8, 9, 6, 8, 10, 14, 17, 20, 12, 10, 8, 6, 11, 9, 7],
    "NO2": [16, 18, 14, 16, 18, 22, 30, 31, 20, 19, 17, 18, 19, 17, 15],
    "PM10": [52, 54, 48, 44, 56, 64, 90, 154, 66, 57, 55, 52, 56, 52, 48],
    "PM2_5": [18, 18, 14, 13, 20, 25, 38, 87, 23, 18, 16, 18, 20, 19, 15],
    "AQI": [52, 54, 48, 44, 56, 64, 90, 190, 66, 57, 55, 52, 56, 52, 48],
    "AQI_Remarks": [
        "Satisfactory", "Satisfactory", "Good",
        "Good", "Satisfactory", "Satisfactory",
        "Satisfactory", "Moderate", "Satisfactory",
        "Satisfactory", "Satisfactory", "Satisfactory",
        "Satisfactory", "Satisfactory", "Good"
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%Y")

# Save CSV
output_path = project_root / "dataset" / "cleaned" / "chennai_air_quality_2025.csv"

df.to_csv(output_path, index=False)

# 1. Check first five records
print("\nFIRST 5 RECORDS")
print(df.head())

# 2. Check dataset information
print("\nDATASET INFORMATION")
df.info()

# 3. Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 4. Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# 5. Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# 6. Check date range
print("\nDATE RANGE")
print(df["Date"].min(), "to", df["Date"].max())

print(df)
print("\nDataset saved successfully!")
print("\nDataset shape:", df.shape)