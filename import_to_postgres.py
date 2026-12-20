
import pandas as pd
import psycopg2
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent

# CSV file paths
TRAFFIC_FILE = BASE_DIR / "datasets" / "traffic_data_cleaned.csv"
GRIEVANCE_FILE = BASE_DIR / "datasets" / "grievance_data_cleaned.csv"

# PostgreSQL connection
conn = psycopg2.connect(
    host="localhost",
    database="smart_city",
    user="postgres",
    password="23022008"
)

cursor = conn.cursor()

try:
    # Import traffic data
    traffic_df = pd.read_csv(TRAFFIC_FILE)
    traffic_df.columns = traffic_df.columns.str.strip()

    for _, row in traffic_df.iterrows():
        cursor.execute("""
            INSERT INTO traffic_data
            (time, date, day_of_week, car_count,
             bike_count, bus_count, truck_count, total)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            row["Time"],
            row["Date"],
            row["Day of the week"],
            int(row["CarCount"]),
            int(row["BikeCount"]),
            int(row["BusCount"]),
            int(row["TruckCount"]),
            int(row["Total"])
        ))

    # Import grievance data
    grievance_df = pd.read_csv(GRIEVANCE_FILE)
    grievance_df.columns = grievance_df.columns.str.strip()

    for _, row in grievance_df.iterrows():
        cursor.execute("""
            INSERT INTO grievance_data
            (grievance_text, category)
            VALUES (%s, %s)
        """, (
            row["Text"],
            row["Category"]
        ))

    conn.commit()

    print("Traffic records imported:", len(traffic_df))
    print("Grievance records imported:", len(grievance_df))
    print("Data import completed successfully!")

except Exception as e:
    conn.rollback()
    print("Import error:", e)

finally:
    cursor.close()
    conn.close()
