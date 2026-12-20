import sqlite3

# Connect to database
connection = sqlite3.connect("smart_city.db")
cursor = connection.cursor()

# Read SQL file
with open("sql/queries.sql", "r", encoding="utf-8") as file:
    sql_code = file.read()

print("\n================================")
print("       SMART CITY SQL ANALYSIS")
print("================================")

try:
    queries = sql_code.split(";")

    for query in queries:

        # Remove SQL comment lines
        query = "\n".join(
            line for line in query.splitlines()
            if not line.strip().startswith("--")
        ).strip()

        if query:
            # Execute SQL query
            cursor.execute(query)

            # Display query results
            if cursor.description:
                print("\nQUERY RESULT:")
                for row in cursor.fetchall():
                    print(row)

    print("\nALL SQL QUERIES COMPLETED SUCCESSFULLY!")

except sqlite3.Error as error:
    print("SQL ERROR:", error)

finally:
    connection.close()
    print("\nDatabase connection closed.")