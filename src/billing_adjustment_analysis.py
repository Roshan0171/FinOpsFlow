
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "cleaned_billing.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

# Load billing data
df = pd.read_csv(INPUT_FILE)

# Convert numerical fields
df["BilledCost"] = pd.to_numeric(
    df["BilledCost"], errors="coerce"
)

df["ConsumedQuantity"] = pd.to_numeric(
    df["ConsumedQuantity"], errors="coerce"
)

# Identify billing adjustment records
df["AdjustmentType"] = "Regular Billing"

df.loc[
    df["ChargeCategory"].eq("Credit"),
    "AdjustmentType"
] = "Credit"

df.loc[
    df["ChargeCategory"].eq("Adjustment"),
    "AdjustmentType"
] = "Provider Adjustment"

df.loc[
    (df["ChargeCategory"].eq("Usage")) &
    ((df["BilledCost"] < 0) |
     (df["ConsumedQuantity"] < 0)),
    "AdjustmentType"
] = "Potential Usage Reversal"

# Extract adjustment records
adjustments = df[
    df["AdjustmentType"] != "Regular Billing"
].copy()

# Generate provider-wise summary
summary = adjustments.groupby(
    ["ProviderName", "AdjustmentType"],
    dropna=False
).agg(
    Record_Count=("Id", "count"),
    Total_Billed_Cost=("BilledCost", "sum"),
    Negative_Cost_Records=(
        "BilledCost",
        lambda x: (x < 0).sum()
    )
).reset_index()

summary["Total_Billed_Cost"] = (
    summary["Total_Billed_Cost"].round(6)
)

# Save reports
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

adjustment_file = (
    OUTPUT_DIR / "billing_adjustment_report.csv"
)

summary_file = (
    OUTPUT_DIR / "billing_adjustment_summary.csv"
)

adjustments.to_csv(adjustment_file, index=False)
summary.to_csv(summary_file, index=False)

# Display results
print("=" * 55)
print("FINOPSFLOW - BILLING ADJUSTMENT ANALYSIS")
print("=" * 55)

print("\nTotal Billing Records:", len(df))
print("Adjustment Records:", len(adjustments))

print("\nAdjustment Classification:")
print(adjustments["AdjustmentType"].value_counts().to_string())

print("\nProvider-wise Adjustment Summary:")
print(summary.to_string(index=False))

print("\nReports Generated:")
print(adjustment_file)
print(summary_file)

print("\nBilling Adjustment Analysis Completed!")
