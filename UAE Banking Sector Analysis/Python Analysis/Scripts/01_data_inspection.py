import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load the monthly banking dataset
df = pd.read_csv("data/banking_monthly.csv")

# Display the first five records
print("\nFIRST FIVE RECORDS")
print(df.head())

# Display dataset dimensions
print("\nDATASET DIMENSIONS")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())

# Inspect column data types
print("\nDATA TYPES")
print(df.dtypes)

# Check missing values in each column
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check overall dataset information
print("\nDATASET INFORMATION")
df.info()

# Convert Reporting_Month to datetime
df["Reporting_Month"] = pd.to_datetime(df["Reporting_Month"])

# Verify the conversion
print("\nREPORTING MONTH DATA TYPE")
print(df["Reporting_Month"].dtype)

# Display the reporting period
print("\nREPORTING PERIOD")
print("First month:", df["Reporting_Month"].min())
print("Last month:", df["Reporting_Month"].max())

# Check chronological order
print("\nCHRONOLOGICAL ORDER")
print("Data is sorted:", df["Reporting_Month"].is_monotonic_increasing)

# Check duplicate reporting months
print("\nDUPLICATE MONTHS")
print("Duplicate months:", df["Reporting_Month"].duplicated().sum())

# Display all reporting months
print("\nREPORTING MONTHS")
print(df["Reporting_Month"].to_list())

# Check credit reconciliation
print("\nCREDIT RECONCILIATION")
print("Credit reconciliation errors:",
      (df["Credit_Reconciliation_Diff"].abs() > 0.000001).sum())

# Check domestic credit components
print("\nDOMESTIC CREDIT COMPONENTS")
print("Domestic credit component errors:",
      (df["Domestic_Credit_Component_Diff"].abs() > 0.000001).sum())

# Check resident deposits
print("\nRESIDENT DEPOSIT RECONCILIATION")
print("Resident deposit errors:",
      (df["Resident_Deposit_Reconciliation_Diff"].abs() > 0.000001).sum())

# Check non-resident deposits
print("\nNON-RESIDENT DEPOSIT RECONCILIATION")
print("Non-resident deposit errors:",
      (df["Non_Resident_Deposit_Reconciliation_Diff"].abs() > 0.000001).sum())

# Check total deposits
print("\nTOTAL DEPOSIT RECONCILIATION")
print("Total deposit errors:",
      (df["Total_Deposit_Reconciliation_Diff"].abs() > 0.000001).sum())

# Select all numerical columns
numeric_df = df.select_dtypes(include="number")

# Generate descriptive statistics
print("\nNUMERICAL SUMMARY")
print(numeric_df.describe().T)

# Check negative values in numerical columns
print("\nNEGATIVE VALUES")
print((numeric_df < 0).sum())

# Examine release status
print("\nRELEASE STATUS")
print(df["Release_Status"].value_counts())

# Display reporting months and their release status
print("\nRELEASE STATUS BY MONTH")
print(df[["Reporting_Month", "Release_Status"]].to_string(index=False))