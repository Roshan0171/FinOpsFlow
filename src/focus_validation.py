
import pandas as pd
from pathlib import Path

# Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "processed" / "cleaned_billing.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

# Load cleaned billing data
df = pd.read_csv(INPUT_FILE)

print("=" * 55)
print("FINOPSFLOW - FOCUS DATA VALIDATION")
print("=" * 55)

issues = []

# 1. Required column validation
required_columns = [
    "Id",
    "BilledCost",
    "BillingCurrency",
    "BillingPeriodStart",
    "BillingPeriodEnd",
    "ChargePeriodStart",
    "ChargePeriodEnd",
    "ProviderName",
    "ServiceName"
]

for column in required_columns:
    if column not in df.columns:
        issues.append({
            "Check": "Required Column",
            "Column": column,
            "Issue": "Required column is missing",
            "Affected_Records": 0
        })

# Continue only when all required columns exist
if not all(column in df.columns for column in required_columns):
    raise ValueError("Required billing columns are missing.")

# 2. Missing critical values
for column in required_columns:
    missing = int(df[column].isna().sum())

    if missing > 0:
        issues.append({
            "Check": "Missing Values",
            "Column": column,
            "Issue": "Missing critical values",
            "Affected_Records": missing
        })

# 3. Billed cost validation
df["BilledCost"] = pd.to_numeric(
    df["BilledCost"], errors="coerce"
)

invalid_costs = int(df["BilledCost"].isna().sum())

if invalid_costs > 0:
    issues.append({
        "Check": "Cost Validation",
        "Column": "BilledCost",
        "Issue": "Missing or non-numeric billed costs",
        "Affected_Records": invalid_costs
    })

# Negative costs are preserved because credits and adjustments
# can legitimately produce negative billing amounts.

# 4. Billing currency validation
invalid_currency = int(
    (df["BillingCurrency"].isna() |
     (df["BillingCurrency"].astype("string").str.strip() == "")).sum()
)

if invalid_currency > 0:
    issues.append({
        "Check": "Currency Validation",
        "Column": "BillingCurrency",
        "Issue": "Missing or empty billing currency",
        "Affected_Records": invalid_currency
    })

# 5. Date validation
date_columns = [
    "BillingPeriodStart",
    "BillingPeriodEnd",
    "ChargePeriodStart",
    "ChargePeriodEnd"
]

for column in date_columns:
    df[column] = pd.to_datetime(
        df[column], errors="coerce", utc=True
    )

    invalid_dates = int(df[column].isna().sum())

    if invalid_dates > 0:
        issues.append({
            "Check": "Date Validation",
            "Column": column,
            "Issue": "Invalid or missing dates",
            "Affected_Records": invalid_dates
        })

# 6. Billing period consistency
invalid_billing = (
    df["BillingPeriodStart"] > df["BillingPeriodEnd"]
).sum()

if invalid_billing > 0:
    issues.append({
        "Check": "Billing Period",
        "Column": "BillingPeriodStart/End",
        "Issue": "Billing start date is after end date",
        "Affected_Records": int(invalid_billing)
    })

# 7. Charge period consistency
invalid_charge = (
    df["ChargePeriodStart"] > df["ChargePeriodEnd"]
).sum()

if invalid_charge > 0:
    issues.append({
        "Check": "Charge Period",
        "Column": "ChargePeriodStart/End",
        "Issue": "Charge start date is after end date",
        "Affected_Records": int(invalid_charge)
    })

# 8. Duplicate billing IDs
duplicate_ids = int(
    df["Id"].duplicated(keep=False).sum()
)

if duplicate_ids > 0:
    issues.append({
        "Check": "Duplicate ID",
        "Column": "Id",
        "Issue": "Duplicate billing identifiers",
        "Affected_Records": duplicate_ids
    })

# 9. Generate validation report
report = pd.DataFrame(
    issues,
    columns=[
        "Check",
        "Column",
        "Issue",
        "Affected_Records"
    ]
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

report_file = OUTPUT_DIR / "focus_validation_report.csv"
report.to_csv(report_file, index=False)

# 10. Display results
print("\nDataset Records:", len(df))
print("Dataset Columns:", len(df.columns))
print("Validation Issues:", len(issues))

if issues:
    print("\nValidation Findings:")
    print(report.to_string(index=False))
else:
    print("\nAll implemented validation checks passed!")

print("\nValidation report saved:")
print(report_file)

print("\nFOCUS validation completed.")
