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
# Identify columns that contain only missing values
empty_columns = df.columns[df.isnull().all()].tolist()

print("\nCompletely Empty Columns:")
print(empty_columns)
# Create a copy of the original dataset
cleaned_df = df.copy()

# Remove completely empty columns
cleaned_df = cleaned_df.dropna(axis=1, how="all")

# Display updated dataset information
print("\nDataset After Removing Empty Columns:")
print(cleaned_df.shape)

print("\nRemaining Empty Columns:")
print(cleaned_df.columns[cleaned_df.isnull().all()].tolist())
# Check missing values in the cleaned dataset
print("\nMissing Values After Removing Empty Columns:")
print(cleaned_df.isnull().sum())
# Display columns containing missing values
missing_data = cleaned_df.isnull().sum()

print("\nColumns With Missing Values:")
print(missing_data[missing_data > 0].sort_values(ascending=False))
# Check missing values in numerical columns
print("\nMissing Values in Numerical Columns:")
print(cleaned_df.select_dtypes(include="number").isnull().sum())
# Inspect rows with missing contracted cost
print("\nRecords With Missing Contracted Cost:")

print(
    cleaned_df.loc[
        cleaned_df["ContractedCost"].isnull(),
        ["ProviderName", "ServiceName", "BilledCost",
         "EffectiveCost", "ContractedCost", "ContractedUnitPrice"]
    ]
)
# Investigate Oracle billing records
oracle_data = cleaned_df[
    cleaned_df["ProviderName"] == "Oracle"
]

print("\nOracle Billing Records:")
print(
    oracle_data[
        ["ServiceName", "ChargeCategory", "BilledCost",
         "EffectiveCost", "ListCost", "PricingCategory",
         "ContractedCost"]
    ].to_string(index=False)
)

# Check duplicate records
print("\nDuplicate Records Analysis:")

print("Total Duplicate Rows:")
print(cleaned_df.duplicated().sum())

print("\nDuplicate IDs:")
print(cleaned_df["Id"].duplicated().sum())

print("\nTotal Unique IDs:")
print(cleaned_df["Id"].nunique())

# Convert date columns into datetime format

date_columns = [
    "BillingPeriodStart",
    "BillingPeriodEnd",
    "ChargePeriodStart",
    "ChargePeriodEnd"
]

for column in date_columns:
    cleaned_df[column] = pd.to_datetime(
        cleaned_df[column],
        errors="coerce",
        utc=True
    )

# Display updated date information
print("\nDate Columns After Conversion:")

print(cleaned_df[date_columns].dtypes)

print("\nSample Converted Dates:")
print(cleaned_df[date_columns].head())

# Validate converted date columns

print("\nDate Validation Results:")

for column in date_columns:
    print(
        column,
        "- Missing dates:",
        cleaned_df[column].isnull().sum()
    )

# Check billing period consistency
invalid_billing_periods = cleaned_df[
    cleaned_df["BillingPeriodStart"] >
    cleaned_df["BillingPeriodEnd"]
]

print("\nInvalid Billing Period Records:")
print(len(invalid_billing_periods))
# Check charge period consistency

invalid_charge_periods = cleaned_df[
    cleaned_df["ChargePeriodStart"] >
    cleaned_df["ChargePeriodEnd"]
]

print("\nInvalid Charge Period Records:")
print(len(invalid_charge_periods))
# Investigate missing numerical values

print("\nRecords With Missing Consumed Quantity:")
print(
    cleaned_df.loc[
        cleaned_df["ConsumedQuantity"].isnull(),
        ["ProviderName", "ServiceName", "ConsumedQuantity",
         "ConsumedUnit", "BilledCost"]
    ]
)

print("\nRecords With Missing List Unit Price:")
print(
    cleaned_df.loc[
        cleaned_df["ListUnitPrice"].isnull(),
        ["ProviderName", "ServiceName", "ListUnitPrice",
         "BilledCost"]
    ]
)
# Inspect the billing record with missing numerical values

print("\nComplete Record With Missing Numerical Values:")
print(
    cleaned_df.loc[
        cleaned_df["ConsumedQuantity"].isnull()
    ].T
)
# Document data quality decisions

print("\nData Quality Decisions:")
print("1. Completely empty columns removed.")
print("2. Missing optional billing fields preserved.")
print("3. Oracle pricing fields preserved as missing.")
print("4. AWS promotional credit record preserved.")
print("5. Negative billing amounts retained.")
print("6. Date columns converted and validated.")
print("7. No duplicate records found.")
# Save cleaned dataset

cleaned_df.to_csv(
    "data/processed/cleaned_billing.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")
print("File: data/processed/cleaned_billing.csv")
