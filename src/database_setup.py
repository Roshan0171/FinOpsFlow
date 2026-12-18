
import duckdb
import os

# Define database location
db_path = os.path.join("database", "finopsflow.duckdb")

# Create database connection
connection = duckdb.connect(db_path)

print("FinOpsFlow database connected successfully!")

# Display DuckDB version
version = connection.execute(
    "SELECT version()"
).fetchone()

print("DuckDB Version:", version[0])

# Close connection
connection.close()

print("Database connection closed.")
