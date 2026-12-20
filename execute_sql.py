
import sqlite3

# Step 1: Connect to database
conn = sqlite3.connect("smart_city.db")

# Step 2: Read SQL file
with open("sql/create_tables.sql", "r") as file:
    sql_script = file.read()

# Step 3: Execute SQL commands
conn.executescript(sql_script)

# Step 4: Save changes
conn.commit()

print("Tables created successfully!")

# Step 5: Close connection
conn.close()
