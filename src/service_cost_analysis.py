
import duckdb

connection = duckdb.connect("database/finopsflow.duckdb")

query = """
SELECT
    ProviderName,
    ServiceName,
    COUNT(*) AS Total_Records,
    ROUND(SUM(BilledCost), 4) AS Total_Expenditure
FROM cloud_billing
GROUP BY ProviderName, ServiceName
ORDER BY Total_Expenditure DESC
LIMIT 10;
"""

result = connection.execute(query).fetchdf()

print("\nTOP 10 CLOUD SERVICES BY EXPENDITURE")
print("=" * 75)
print(result.to_string(index=False))

connection.close()
