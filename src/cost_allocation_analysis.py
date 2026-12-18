
import duckdb

connection = duckdb.connect("database/finopsflow.duckdb")

query = """
SELECT
    ProviderName,
    SubAccountName,
    SubAccountId,
    COUNT(*) AS Total_Records,
    ROUND(SUM(BilledCost), 4) AS Total_Expenditure,
    ROUND(AVG(BilledCost), 4) AS Average_Cost
FROM cloud_billing
GROUP BY
    ProviderName,
    SubAccountName,
    SubAccountId
ORDER BY Total_Expenditure DESC
LIMIT 15;
"""

result = connection.execute(query).fetchdf()

print("\nCLOUD COST ALLOCATION BY SUB-ACCOUNT")
print("=" * 90)
print(result.to_string(index=False))

connection.close()
