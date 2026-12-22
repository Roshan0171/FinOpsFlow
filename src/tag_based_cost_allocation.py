
import pandas as pd
import json
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "cleaned_billing.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

# Load billing data
df = pd.read_csv(INPUT_FILE)

# Convert billed cost to numeric
df["BilledCost"] = pd.to_numeric(
    df["BilledCost"], errors="coerce"
).fillna(0)

# Parse JSON tags safely
def parse_tags(value):
    if pd.isna(value) or str(value).strip() == "":
        return {}

    try:
        parsed = json.loads(value)
        return parsed if isinstance(parsed, dict) else {}
    except (json.JSONDecodeError, TypeError):
        return {}

df["ParsedTags"] = df["Tags"].apply(parse_tags)

# Extract allocation dimensions
for key in ["application", "environment", "business_unit"]:
    df[key] = df["ParsedTags"].apply(
        lambda tags: tags.get(key)
    )

# Identify missing allocation information
for key in ["application", "environment", "business_unit"]:
    df[key] = df[key].fillna("Unallocated")

# Generate allocation summaries
dimensions = ["application", "environment", "business_unit"]

for dimension in dimensions:
    summary = df.groupby(dimension).agg(
        Record_Count=("Id", "count"),
        Total_Billed_Cost=("BilledCost", "sum"),
        Average_Billed_Cost=("BilledCost", "mean")
    ).reset_index()

    summary["Total_Billed_Cost"] = (
        summary["Total_Billed_Cost"].round(6)
    )

    summary["Average_Billed_Cost"] = (
        summary["Average_Billed_Cost"].round(6)
    )

    output_file = (
        OUTPUT_DIR / f"cost_allocation_by_{dimension}.csv"
    )

    summary.to_csv(output_file, index=False)

    print(f"\nCost Allocation by {dimension.upper()}")
    print(summary.sort_values(
        "Total_Billed_Cost",
        ascending=False
    ).head(10).to_string(index=False))

# Calculate reconciliation
original_total = df["BilledCost"].sum()

print("\n" + "=" * 60)
print("FINOPSFLOW - TAG-BASED COST ALLOCATION")
print("=" * 60)

print("Total Billing Records:", len(df))
print("Original Total Billed Cost:", round(original_total, 6))

for dimension in dimensions:
    allocated_total = df.groupby(dimension)["BilledCost"].sum().sum()

    print(
        f"{dimension.title()} Allocation Total:",
        round(allocated_total, 6)
    )

    if abs(original_total - allocated_total) < 0.000001:
        print(f"{dimension.title()} Reconciliation: PASSED")
    else:
        print(f"{dimension.title()} Reconciliation: FAILED")

# Save detailed allocation data
detail_file = OUTPUT_DIR / "tag_based_cost_allocation_detail.csv"

df.drop(columns=["ParsedTags"]).to_csv(
    detail_file,
    index=False
)

print("\nGenerated allocation reports in:", OUTPUT_DIR)
print("Tag-based cost allocation completed!")
