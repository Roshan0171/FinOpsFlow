
import duckdb

# Connect to FinOpsFlow database
connection = duckdb.connect("database/finopsflow.duckdb")

# Analyse cloud expenditure by provider
query = """
SELECT
    ProviderName,
    COUNT(*) AS Total_Records,
    ROUND(SUM(BilledCost), 4) AS Total_Expenditure,
    ROUND(AVG(BilledCost), 4) AS Average_Cost
FROM cloud_billing
GROUP BY ProviderName
ORDER BY Total_Expenditure DESC;
"""

# Execute SQL query
result = connection.execute(query).fetchdf()

print("\nCLOUD COST ANALYSIS BY PROVIDER")
print("=" * 65)
print(result.to_string(index=False))

# Close database connection
connection.close()

