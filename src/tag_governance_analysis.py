
import pandas as pd
import json
from pathlib import Path
from collections import Counter

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "cleaned_billing.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

# Load billing data
df = pd.read_csv(INPUT_FILE)

# Required allocation tags
REQUIRED_TAGS = [
    "application",
    "environment",
    "business_unit"
]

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

# Record-level governance analysis
governance_records = []

for _, row in df.iterrows():

    tags = row["ParsedTags"]

    if not tags:
        status = "Completely Untagged"
    elif all(tags.get(key) for key in REQUIRED_TAGS):
        status = "Fully Tagged"
    else:
        status = "Missing Standard Allocation Tags"

    missing_tags = [
        key for key in REQUIRED_TAGS
        if not tags.get(key)
    ]

    governance_records.append({
        "Id": row["Id"],
        "ProviderName": row["ProviderName"],
        "ServiceName": row["ServiceName"],
        "BilledCost": row["BilledCost"],
        "Tag_Count": len(tags),
        "Tag_Status": status,
        "Missing_Standard_Tags": ", ".join(missing_tags),
        "Available_Tag_Keys": ", ".join(tags.keys())
    })

governance_df = pd.DataFrame(governance_records)

# Tag key frequency analysis
tag_key_counter = Counter(
    key
    for tags in df["ParsedTags"]
    for key in tags.keys()
)

tag_key_report = pd.DataFrame(
    tag_key_counter.items(),
    columns=["Tag_Key", "Record_Count"]
)

tag_key_report["Coverage_Percentage"] = (
    tag_key_report["Record_Count"] / len(df) * 100
).round(2)

tag_key_report = tag_key_report.sort_values(
    "Record_Count",
    ascending=False
)

# Summary report
status_summary = governance_df.groupby(
    "Tag_Status"
).agg(
    Record_Count=("Id", "count"),
    Total_Billed_Cost=("BilledCost", "sum")
).reset_index()

status_summary["Coverage_Percentage"] = (
    status_summary["Record_Count"] / len(df) * 100
).round(2)

status_summary["Total_Billed_Cost"] = (
    status_summary["Total_Billed_Cost"].round(6)
)

# Save reports
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

governance_file = OUTPUT_DIR / "tag_governance_report.csv"
summary_file = OUTPUT_DIR / "tag_governance_summary.csv"
tag_key_file = OUTPUT_DIR / "tag_key_analysis.csv"

governance_df.to_csv(governance_file, index=False)
status_summary.to_csv(summary_file, index=False)
tag_key_report.to_csv(tag_key_file, index=False)

# Display results
print("=" * 60)
print("FINOPSFLOW - TAG GOVERNANCE ANALYSIS")
print("=" * 60)

print("\nTotal Billing Records:", len(df))

print("\nTag Governance Summary:")
print(status_summary.to_string(index=False))

print("\nTop 15 Tag Keys:")
print(tag_key_report.head(15).to_string(index=False))

print("\nReports Generated:")
print(governance_file)
print(summary_file)
print(tag_key_file)

print("\nTag Governance Analysis Completed!")
