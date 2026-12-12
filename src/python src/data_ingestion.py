print("Welcome to FinOpsFlow!")
print("Cloud Cost Intelligence System")
print("Project setup successful.")  
import pandas as pd
# Load cloud billing dataset
df = pd.read_csv("data/focus_sample.csv")

# Display first five records
print(df.head())
# Display dataset dimensions
print("\nDataset Shape:")
print(df.shape)

# Display all column names
print("\nColumn Names:")
print(df.columns.tolist())

# Display dataset information
print("\nDataset Information:")
df.info()
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Calculate missing value percentage
print("\nMissing Value Percentage:")
print((df.isnull().sum() / len(df)) * 100)
# Analyse cloud providers
print("\nCloud Providers:")
print(df["ProviderName"].value_counts())

# Analyse cloud services
print("\nTop 10 Cloud Services:")
print(df["ServiceName"].value_counts().head(10))

# Analyse billing currencies
print("\nBilling Currencies:")
print(df["BillingCurrency"].value_counts())

# Calculate cost by provider and currency
print("\nCost by Provider and Currency:")
print(
    df.groupby(["BillingCurrency", "ProviderName"])["BilledCost"]
    .sum()
)
# Calculate cost by cloud service
service_cost = df.groupby("ServiceName")["BilledCost"].sum()

# Sort services by highest cost
service_cost = service_cost.sort_values(ascending=False)

print("\nTop 10 Most Expensive Cloud Services:")
print(service_cost.head(10).round(4))

# Calculate total cloud expenditure
total_cost = df["BilledCost"].sum()

print("\nTotal Cloud Expenditure:")
print(round(total_cost, 4), "USD")