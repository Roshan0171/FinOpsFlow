
import duckdb
import os

# Connect to the FinOpsFlow database
connection = duckdb.connect("database/finopsflow.duckdb")

# Detect potential anomalies using service-wise 95th percentile
query = """
WITH service_statistics AS (
    SELECT
        ProviderName,
        ServiceName,
        COUNT(*) AS Positive_Records,
        QUANTILE_CONT(BilledCost, 0.95) AS P95_Threshold
    FROM cloud_billing
    WHERE BilledCost > 0
    GROUP BY ProviderName, ServiceName
    HAVING COUNT(*) >= 20
),
potential_anomalies AS (
    SELECT
        b.ProviderName,
        b.ServiceName,
        b.BilledCost,
        b.ChargePeriodStart,
        s.Positive_Records,
        ROUND(s.P95_Threshold, 6) AS P95_Threshold
    FROM cloud_billing b
    JOIN service_statistics s
        ON b.ProviderName = s.ProviderName
        AND b.ServiceName = s.ServiceName
    WHERE b.BilledCost > s.P95_Threshold
)
SELECT *
FROM potential_anomalies
ORDER BY BilledCost DESC;
"""

# Execute query
result = connection.execute(query).fetchdf()

# Export anomaly report
os.makedirs("data/processed", exist_ok=True)

result.to_csv(
    "data/processed/anomaly_report.csv",
    index=False
)

# Display results
print("\nPOTENTIAL CLOUD SPENDING ANOMALIES")
print("=" * 95)

if result.empty:
    print("No potential anomalies detected.")
else:
    print(result.to_string(index=False))

print("\nTotal potential anomalies:", len(result))
print("\nAnomaly report exported successfully!")
print("File: data/processed/anomaly_report.csv")

# Close database connection
connection.close()

