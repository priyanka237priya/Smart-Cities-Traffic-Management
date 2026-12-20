
import sqlite3

print("NEW TRAFFIC AND GRIEVANCE DATA CHECK")

conn = sqlite3.connect("smart_city.db")
cursor = conn.cursor()

# TRAFFIC DATA
print("\n========== TRAFFIC DATA ==========")

cursor.execute("SELECT COUNT(*) FROM traffic")
print("Total Traffic Records:", cursor.fetchone()[0])

cursor.execute("SELECT * FROM traffic LIMIT 5")

for row in cursor.fetchall():
    print(row)

# GRIEVANCE DATA
print("\n========== GRIEVANCE DATA ==========")

cursor.execute("SELECT COUNT(*) FROM grievances")
print("Total Grievance Records:", cursor.fetchone()[0])

cursor.execute("SELECT * FROM grievances LIMIT 5")

for row in cursor.fetchall():
    print(row)

conn.close()

print("\nDATA CHECK COMPLETED")
