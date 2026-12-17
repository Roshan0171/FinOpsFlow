# FinOpsFlow – Data Cleaning Report

## 1. Project Overview
FinOpsFlow is a Cloud Cost Intelligence System designed to analyse cloud billing data.

## 2. Dataset Information
- Dataset: FOCUS Sample Data
- Original records: 1,000
- Original columns: 44
- Data source: FinOps Foundation

## 3. Data Cleaning Activities
1. Created a separate copy of the original dataset.
2. Removed 2 completely empty columns.
3. Investigated missing values.
4. Preserved meaningful missing values.
5. Converted 4 date columns into UTC datetime format.
6. Validated billing and charge periods.
7. Checked duplicate records and IDs.

## 4. Data Quality Results
- Cleaned dataset: 1,000 rows × 42 columns.
- Completely empty columns remaining: 0.
- Duplicate rows: 0.
- Duplicate IDs: 0.
- Invalid billing periods: 0.
- Invalid charge periods: 0.
- Missing date values: 0.

## 5. Data Handling Decisions
- Preserved optional billing fields with missing values.
- Preserved Oracle pricing fields with missing values.
- Preserved the AWS promotional credit record.
- Retained negative billing amounts representing credits.

## 6. Output File
`data/processed/cleaned_billing.csv`

## 7. Conclusion
The billing dataset has been cleaned and validated. It is ready for the next stages of FinOpsFlow, including FOCUS data standardisation and SQL-based analysis.