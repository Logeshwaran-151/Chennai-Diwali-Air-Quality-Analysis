import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]

# Load existing Besant Nagar dataset
besant = pd.read_csv(
    project_root / "dataset" / "cleaned" /
    "chennai_air_quality_2025.csv"
)

dates = pd.date_range("2025-10-13", periods=15)

# Data from TNPCB report, pages 14–19
locations = {
    "T. Nagar": {
        "SO2": [10,11,13,9,12,15,15,23,13,12,9,12,13,11,6],
        "NO2": [24,25,23,20,21,25,28,34,23,21,19,20,22,19,12],
        "PM10": [72,65,70,68,74,80,88,236,73,70,68,65,66,64,56],
        "PM2_5": [28,24,28,18,25,30,36,112,22,20,22,20,23,21,19],
        "AQI": [72,65,70,68,74,80,88,273,73,70,68,65,66,64,56],
        "AQI_Remarks": ["Satisfactory"]*7 + ["Poor"] + ["Satisfactory"]*7
    },

    "Nungambakkam": {
        "SO2": [11,10,12,8,11,16,12,26,14,11,10,10,10,8,9],
        "NO2": [17,21,22,18,19,28,22,38,22,20,16,19,17,16,18],
        "PM10": [62,59,64,56,58,69,85,282,72,62,66,62,63,62,54],
        "PM2_5": [23,21,23,16,19,25,30,154,25,15,18,18,20,18,16],
        "AQI": [62,59,64,56,58,69,85,326,72,62,66,62,63,62,54],
        "AQI_Remarks": ["Satisfactory"]*7 + ["Very Poor"] + ["Satisfactory"]*7
    },

    "Triplicane": {
        "SO2": [9,11,9,7,13,10,19,20,13,8,9,7,9,8,7],
        "NO2": [14,16,20,15,20,19,32,36,21,17,15,18,20,15,16],
        "PM10": [56,54,56,54,60,71,96,214,68,58,60,54,57,53,46],
        "PM2_5": [21,19,22,17,20,23,40,98,24,16,17,16,19,18,14],
        "AQI": [56,54,56,54,60,71,96,227,68,58,60,54,57,53,46],
        "AQI_Remarks": ["Satisfactory"]*7 + ["Poor"] + ["Satisfactory"]*6 + ["Good"]
    },

    "Sowcarpet": {
        "SO2": [13,8,10,10,14,17,22,22,15,9,11,9,7,6,10],
        "NO2": [26,25,25,17,23,26,36,33,24,16,17,21,18,18,21],
        "PM10": [64,58,60,58,68,84,108,267,75,65,62,58,59,60,58],
        "PM2_5": [22,23,25,20,22,30,44,108,26,17,19,19,21,20,18],
        "AQI": [64,58,60,58,68,84,105,260,75,65,62,58,59,60,58],
        "AQI_Remarks": ["Satisfactory"]*6 + ["Moderate", "Poor"] + ["Satisfactory"]*7
    },

    "Valasaravakkam": {
        "SO2": [15,12,14,13,12,18,24,30,11,10,12,11,12,10,8],
        "NO2": [24,20,27,24,22,27,38,40,20,17,19,23,19,20,19],
        "PM10": [66,67,72,68,72,88,114,323,70,68,65,63,67,64,59],
        "PM2_5": [22,22,29,22,23,28,46,162,22,19,21,21,20,22,20],
        "AQI": [66,67,72,68,72,88,109,332,70,68,65,63,67,64,59],
        "AQI_Remarks": ["Satisfactory"]*6 + ["Moderate", "Very Poor"] + ["Satisfactory"]*7
    },

    "Tiruvottiyur": {
        "SO2": [11,10,12,11,9,16,19,18,10,11,10,8,11,9,5],
        "NO2": [19,22,25,19,17,28,30,29,18,19,18,17,21,15,14],
        "PM10": [54,52,56,45,54,67,98,158,63,62,58,55,53,56,44],
        "PM2_5": [18,20,23,15,19,28,41,92,19,18,18,17,19,17,13],
        "AQI": [54,52,56,45,54,67,98,207,63,62,58,55,53,56,44],
        "AQI_Remarks": ["Satisfactory"]*3 + ["Good"] + ["Satisfactory"]*4 + ["Poor"] + ["Satisfactory"]*5 + ["Good"]
    }
}

# Convert each location into a DataFrame
frames = [besant]

for location, values in locations.items():

    location_df = pd.DataFrame(values)

    location_df["Date"] = dates
    location_df["Location"] = location

    frames.append(location_df)

# Combine all locations
final_df = pd.concat(frames, ignore_index=True)

# Save combined dataset
output = project_root / "dataset" / "cleaned" / "chennai_all_locations_2025.csv"

final_df.to_csv(output, index=False)

print(final_df.head())
print("\nFinal dataset shape:", final_df.shape)
print("\nLocation count:", final_df["Location"].nunique())
print("\nRecords per location:")
print(final_df["Location"].value_counts())

print("\nCombined dataset saved successfully!")