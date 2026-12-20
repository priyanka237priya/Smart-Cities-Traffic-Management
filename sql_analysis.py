
import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
conn = sqlite3.connect(BASE_DIR / "smart_city.db")

# Read traffic data
traffic_df = pd.read_sql_query(
    "SELECT * FROM traffic", conn
)

# Read grievance data
grievance_df = pd.read_sql_query(
    "SELECT * FROM grievances", conn
)

print("\n========== TRAFFIC DATA ==========")
print(traffic_df.to_string(index=False))

print("\n========== GRIEVANCE DATA ==========")
print(grievance_df.to_string(index=False))

print("\nTRAFFIC SHAPE:", traffic_df.shape)
print("GRIEVANCE SHAPE:", grievance_df.shape)

conn.close()

print("\nSQL DATA LOADED SUCCESSFULLY!")

# =====================================
# SQL DATA ANALYSIS
# =====================================

print("\n========== TRAFFIC ANALYSIS ==========")

# Total traffic records
print("Total Traffic Records:", len(traffic_df))

# Traffic column names
print("Traffic Columns:", traffic_df.columns.tolist())

# Traffic condition distribution
for column in traffic_df.columns:
    if traffic_df[column].dtype == "object":
        print("\nDistribution of", column)
        print(traffic_df[column].value_counts())


print("\n========== GRIEVANCE ANALYSIS ==========")

# Total grievance records
print("Total Grievances:", len(grievance_df))

# Grievance column names
print("Grievance Columns:", grievance_df.columns.tolist())

# Grievance category distribution
if "category" in grievance_df.columns:
    print("\nGrievance Category Distribution:")
    print(grievance_df["category"].value_counts())

