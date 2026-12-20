
import sqlite3

# Create SQLite database
conn = sqlite3.connect("smart_city.db")

print("Database created successfully!")

conn.close()
