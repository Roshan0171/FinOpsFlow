
import duckdb

connection = duckdb.connect("database/finopsflow.duckdb")

query = """
SELECT
    DATE_TRUNC('month', ChargePeriodStart) AS Billing_Month,
    ProviderName,
    ROUND(SUM(BilledCost), 4) AS Total_Expenditure
FROM cloud_billing
GROUP BY Billing_Month, ProviderName
ORDER BY Billing_Month, ProviderName;
"""

result = connection.execute(query).fetchdf()

print("\nMONTHLY CLOUD EXPENDITURE")
print("=" * 65)
print(result.to_string(index=False))

connection.close()

