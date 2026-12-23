# FinOpsFlow - MotherDuck Setup

## Cloud Database
- Platform: MotherDuck
- Database: finopsflow
- Raw schema: raw
- Analytics schema: analytics

## Uploaded Dataset
- Table: raw.cleaned_billing
- Records: 1,000
- Columns: 42
- Providers: AWS, Microsoft Azure, Oracle
- Source: data/processed/cleaned_billing.csv

## Verified Analytics Views

1. provider_cost_summary
   - Cloud provider
   - Total records
   - Total cost
   - Average cost

2. service_cost_summary
   - Provider and service
   - Total records
   - Total cost
   - Average cost

3. monthly_cost_summary
   - Billing month
   - Provider
   - Total records
   - Monthly cost

4. account_cost_summary
   - Provider
   - Sub-account name and ID
   - Total records
   - Account cost

## Validation
All four analytics views were created and queried successfully.
Provider-level analysis returned AWS, Microsoft and Oracle.

## Next Milestone
Connect MotherDuck to Preset (Apache Superset) and build the FinOpsFlow dashboard.
