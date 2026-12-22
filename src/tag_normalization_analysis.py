
import pandas as pd
import json
from collections import Counter

# Load cleaned billing data
df = pd.read_csv("data/processed/cleaned_billing.csv")

tag_key_counter = Counter()

# Collect all tag keys
for tag_value in df["Tags"].dropna():
    try:
        tags = json.loads(tag_value)

        if isinstance(tags, dict):
            tag_key_counter.update(tags.keys())

    except (json.JSONDecodeError, TypeError):
        continue

# Detect leading/trailing whitespace
normalization_rows = []

for original_key, record_count in tag_key_counter.items():

    normalized_key = original_key.strip()

    if original_key != normalized_key:
        normalization_rows.append({
            "Original_Tag_Key": original_key,
            "Suggested_Normalized_Key": normalized_key,
            "Affected_Record_Count": record_count,
            "Issue_Type": "Leading or trailing whitespace"
        })

# Create report
report = pd.DataFrame(normalization_rows)

output_path = "data/processed/tag_normalization_report.csv"
report.to_csv(output_path, index=False)

print("\nFINOPSFLOW - TAG NORMALIZATION ANALYSIS")
print("---------------------------------------")
print("Distinct original tag keys:", len(tag_key_counter))
print(
    "Distinct keys after whitespace normalization:",
    len(set(key.strip() for key in tag_key_counter))
)
print("Inconsistent tag keys detected:", len(report))

if not report.empty:
    print("\nNormalization Findings:")
    print(report.to_string(index=False))
else:
    print("\nNo whitespace inconsistencies detected.")

print("\nReport saved to:", output_path)
