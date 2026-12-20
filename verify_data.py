
import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("smart_city.db")

cursor = conn.cursor()

# Check traffic records
cursor.execute("SELECT COUNT(*) FROM traffic")
print("Traffic records:", cursor.fetchone()[0])

# Check grievance records
cursor.execute("SELECT COUNT(*) FROM grievances")
print("Grievance records:", cursor.fetchone()[0])

# Close connection
conn.close()
