# FinOpsFlow – SQL Analytics Documentation

## 1. Overview

FinOpsFlow uses DuckDB to analyse cloud billing data and generate cost intelligence insights. The cleaned billing dataset contains 1,000 records across AWS, Microsoft Azure and Oracle.

## 2. Database Integration

- Database: DuckDB
- Database file: `database/finopsflow.duckdb`
- Main table: `cloud_billing`
- Records loaded: 1,000
- Columns: 42

## 3. Analytical Modules

### 3.1 Provider-wise Cost Analysis

Analyses total expenditure, record count and average cost for each cloud provider.

### 3.2 Service-wise Cost Analysis

Identifies the highest-spending cloud services and ranks them by total billed cost.

### 3.3 Monthly Cost Analysis

Groups cloud expenditure by billing month and provider to understand monthly spending distribution.

### 3.4 Sub-account Cost Allocation

Analyses cloud expenditure across sub-accounts using provider and account identifiers.

### 3.5 Anomaly Detection

Uses a service-wise 95th percentile threshold to identify potential unusually high billing records.

- Minimum observations: 20 positive-cost records per service.
- Potential anomalies detected: 30.
- Detection results are exported to `data/processed/anomaly_report.csv`.

## 4. Key Findings

- AWS has the highest expenditure in the sample dataset.
- Amazon Elastic Compute Cloud is the largest cost contributor.
- Cloud expenditure varies across providers and services.
- The anomaly detection module identifies records requiring further investigation.

## 5. Output Files

- `data/processed/cleaned_billing.csv`
- `data/processed/anomaly_report.csv`
- `database/finopsflow.duckdb`

## 6. Technology Stack

- Python
- DuckDB
- SQL
- Pandas
- CSV

## 7. Conclusion

The SQL analytics module provides a foundation for cloud cost monitoring, service-level expenditure analysis, account-level cost allocation and potential anomaly identification. Its outputs will support the development of the FinOpsFlow Apache Superset dashboard.