
import duckdb

connection = duckdb.connect("database/finopsflow.duckdb")

query = """
SELECT
    ProviderName,
    ServiceName,
    COUNT(*) AS Positive_Records,
    ROUND(MIN(BilledCost), 6) AS Min_Cost,
    ROUND(MEDIAN(BilledCost), 6) AS Median_Cost,
    ROUND(QUANTILE_CONT(BilledCost, 0.95), 6) AS P95_Cost,
    ROUND(QUANTILE_CONT(BilledCost, 0.99), 6) AS P99_Cost,
    ROUND(MAX(BilledCost), 6) AS Max_Cost
FROM cloud_billing
WHERE BilledCost > 0
GROUP BY ProviderName, ServiceName
HAVING COUNT(*) >= 10
ORDER BY Positive_Records DESC
LIMIT 15;
"""

result = connection.execute(query).fetchdf()

print("\nPOSITIVE CLOUD COST DISTRIBUTION")
print("=" * 110)
print(result.to_string(index=False))

connection.close()

