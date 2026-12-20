
import pandas as pd
import sqlite3

# Read cleaned CSV datasets
traffic = pd.read_csv("datasets/traffic_data_cleaned.csv")
grievance = pd.read_csv("datasets/grievance_data_cleaned.csv")

# Connect to SQLite database
conn = sqlite3.connect("smart_city.db")

# Insert traffic data
traffic.to_sql(
    "traffic",
    conn,
    if_exists="replace",
    index=False
)

# Insert grievance data
grievance.to_sql(
    "grievances",
    conn,
    if_exists="replace",
    index=False
)

print("Traffic data inserted successfully!")
print("Grievance data inserted successfully!")

# Close database connection
conn.close()
