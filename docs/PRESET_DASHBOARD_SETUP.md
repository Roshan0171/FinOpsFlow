# Preset Dashboard Setup

## 1. Overview
FinOpsFlow uses Preset for cloud cost visualization and dashboard reporting. Preset is connected to the MotherDuck cloud database.

## 2. Database Connection
- Platform: MotherDuck
- Database: `finopsflow`
- Preset database connection: `FinOpsFlow MotherDuck`
- Schema: `analytics`
- Connection status: Successfully connected

## 3. Analytics Datasets

The following four analytics views were registered as Preset datasets:

1. `provider_cost_summary`
2. `service_cost_summary`
3. `monthly_cost_summary`
4. `account_cost_summary`

## 4. Charts Created

Four visualizations were created:

| Chart Name | Purpose |
|---|---|
| Total Cloud Cost by Provider | Compares total costs across cloud providers |
| Cloud Cost by Service | Displays cost distribution by cloud service |
| Monthly Cloud Cost Trend | Shows monthly cloud spending trends |
| Cloud Cost by Account | Compares cloud costs across accounts |

## 5. Dashboard

Dashboard Name: **FinOpsFlow – Cloud Cost Intelligence Dashboard**

The dashboard contains all four visualizations and provides a consolidated view of cloud spending.

## 6. Technology Stack
- Python
- Pandas
- DuckDB
- MotherDuck
- Preset
- SQL
- GitHub

## 7. Status
MotherDuck integration, analytics dataset registration, chart creation, and dashboard setup completed successfully.