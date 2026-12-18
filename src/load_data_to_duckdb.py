
import duckdb

# Connect to the FinOpsFlow database
connection = duckdb.connect("database/finopsflow.duckdb")

# Load cleaned billing CSV into DuckDB
connection.execute("""
    CREATE OR REPLACE TABLE cloud_billing AS
    SELECT *
    FROM read_csv_auto('data/processed/cleaned_billing.csv')
""")

# Check number of records
result = connection.execute("""
    SELECT COUNT(*) FROM cloud_billing
""").fetchone()

print("Data loaded successfully!")
print("Total billing records:", result[0])

# Close connection
connection.close()
