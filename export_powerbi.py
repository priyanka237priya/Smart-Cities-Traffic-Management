
import sqlite3
import pandas as pd
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Database path
DB_PATH = BASE_DIR / "smart_city.db"

# Export folder
EXPORT_DIR = BASE_DIR / "datasets"
EXPORT_DIR.mkdir(exist_ok=True)

# Connect to database
conn = sqlite3.connect(DB_PATH)

# Export traffic data
traffic_df = pd.read_sql_query(
    "SELECT * FROM traffic", conn
)

traffic_df.to_csv(
    EXPORT_DIR / "traffic_powerbi.csv",
    index=False
)

# Export grievance data
grievance_df = pd.read_sql_query(
    "SELECT * FROM grievances", conn
)

grievance_df.to_csv(
    EXPORT_DIR / "grievances_powerbi.csv",
    index=False
)

conn.close()

print("Power BI CSV Export Completed!")
print("Traffic records:", len(traffic_df))
print("Grievance records:", len(grievance_df))
