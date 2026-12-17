import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

                                     # Load the banking dataset
df = pd.read_csv("data/banking_monthly.csv")

                                     # Convert reporting month to datetime
df["Reporting_Month"] = pd.to_datetime(df["Reporting_Month"])

# Sort data chronologically
df = df.sort_values("Reporting_Month").reset_index(drop=True)

# Display dataset information
print("Dataset loaded successfully.")
print("Number of records:", len(df))
print("Reporting period:",
      df["Reporting_Month"].min(),
      "to",
      df["Reporting_Month"].max())

# Calculate monthly changes
df["Assets_Change"] = df["Gross_Bank_Assets_AED_Bn"].diff()
df["Credit_Change"] = df["Gross_Credit_AED_Bn"].diff()
df["Deposits_Change"] = df["Bank_Deposits_AED_Bn"].diff()

# Calculate month-over-month growth rates
df["Assets_Growth_pct"] = df["Gross_Bank_Assets_AED_Bn"].pct_change() * 100
df["Credit_Growth_pct"] = df["Gross_Credit_AED_Bn"].pct_change() * 100
df["Deposits_Growth_pct"] = df["Bank_Deposits_AED_Bn"].pct_change() * 100

# Display the results
monthly_results = df[[
    "Reporting_Month",
    "Assets_Change",
    "Assets_Growth_pct",
    "Credit_Change",
    "Credit_Growth_pct",
    "Deposits_Change",
    "Deposits_Growth_pct"
]].copy()

numeric_columns = monthly_results.select_dtypes(include="number").columns

monthly_results[numeric_columns] = monthly_results[numeric_columns].round(2)

print(monthly_results.to_string(index=False))

# Calculate the monthly credit-deposit growth gap
df["Credit_Deposit_Growth_Gap_pp"] = (
    df["Credit_Growth_pct"] - df["Deposits_Growth_pct"]
)

# Display the results
print("\nCREDIT-DEPOSIT GROWTH GAP")

credit_deposit_results = df[[
    "Reporting_Month",
    "Credit_Growth_pct",
    "Deposits_Growth_pct",
    "Credit_Deposit_Growth_Gap_pp"
]].copy()

numeric_columns = credit_deposit_results.select_dtypes(include="number").columns

credit_deposit_results[numeric_columns] = (
    credit_deposit_results[numeric_columns].round(2)
)

print(credit_deposit_results.to_string(index=False))

# Display domestic credit segment columns
print("\nDOMESTIC CREDIT SEGMENT COLUMNS")

segment_columns = [
    col for col in df.columns
    if any(term in col.lower() for term in [
        "government", "gre", "corporate",
        "individual", "ofc"
    ])
]

print(segment_columns)

# Inspect all domestic credit columns
print("\nALL DOMESTIC CREDIT COLUMNS")

domestic_credit_columns = [
    col for col in df.columns
    if "domestic_credit" in col.lower()
]

print(domestic_credit_columns)

# Define domestic credit segments
segments = {
    "Government": "Domestic_Credit_Government_AED_Bn",
    "GREs": "Domestic_Credit_GREs_AED_Bn",
    "Corporate": "Domestic_Credit_Corporate_AED_Bn",
    "Individuals": "Domestic_Credit_Individual_AED_Bn",
    "OFCs": "Domestic_Credit_Other_Financial_Corporations_AED_Bn"
}

# Select August 2025 and August 2026 records
aug_2025 = df.loc[df["Reporting_Month"] == "2025-08-31"].iloc[0]
aug_2026 = df.loc[df["Reporting_Month"] == "2026-08-31"].iloc[0]

# Calculate total domestic credit change
total_change = (
    aug_2026["Domestic_Credit_AED_Bn"]
    - aug_2025["Domestic_Credit_AED_Bn"]
)

# Calculate segment results
segment_results = []

for segment, column in segments.items():
    start_balance = aug_2025[column]
    end_balance = aug_2026[column]

    change = end_balance - start_balance
    growth = (change / start_balance) * 100
    contribution = (change / total_change) * 100

    segment_results.append({
        "Segment": segment,
        "Aug_2025_AED_Bn": start_balance,
        "Aug_2026_AED_Bn": end_balance,
        "Change_AED_Bn": change,
        "Growth_pct": growth,
        "Contribution_pct": contribution
    })

# Create and display the results table
segment_df = pd.DataFrame(segment_results)

print("\nDOMESTIC CREDIT SEGMENT ANALYSIS")
print(segment_df.round(2).to_string(index=False))

print("\nTOTAL DOMESTIC CREDIT CHANGE:", round(total_change, 2), "AED bn")

# Select August 2025 and August 2026
aug_2025 = df.loc[df["Reporting_Month"] == "2025-08-31"].iloc[0]
aug_2026 = df.loc[df["Reporting_Month"] == "2026-08-31"].iloc[0]

# Define deposit categories
deposit_categories = {
    "Resident Deposits": "Resident_Deposits_AED_Bn",
    "Non-Resident Deposits": "Non_Resident_Deposits_AED_Bn"
}

# Calculate deposit growth
deposit_results = []

for category, column in deposit_categories.items():
    start_balance = aug_2025[column]
    end_balance = aug_2026[column]

    change = end_balance - start_balance
    growth = (change / start_balance) * 100

    deposit_results.append({
        "Category": category,
        "Aug_2025_AED_Bn": start_balance,
        "Aug_2026_AED_Bn": end_balance,
        "Change_AED_Bn": change,
        "Growth_pct": growth
    })

deposit_df = pd.DataFrame(deposit_results)

print("\nRESIDENT AND NON-RESIDENT DEPOSIT ANALYSIS")
print(deposit_df.round(2).to_string(index=False))

# Define resident deposit segments
resident_segments = {
    "Corporate": "Resident_Corporate_Deposits_AED_Bn",
    "GREs": "Resident_GREs_Deposits_AED_Bn",
    "Individuals": "Resident_Individual_Deposits_AED_Bn",
    "Government": "Resident_Government_Deposits_AED_Bn",
    "OFCs": "Resident_Other_Financial_Corporations_Deposits_AED_Bn"
}

# Calculate total resident deposit change
total_resident_change = (
    aug_2026["Resident_Deposits_AED_Bn"]
    - aug_2025["Resident_Deposits_AED_Bn"]
)

# Calculate segment results
resident_results = []

for segment, column in resident_segments.items():
    start_balance = aug_2025[column]
    end_balance = aug_2026[column]

    change = end_balance - start_balance
    growth = (change / start_balance) * 100
    contribution = (change / total_resident_change) * 100

    resident_results.append({
        "Segment": segment,
        "Aug_2025_AED_Bn": start_balance,
        "Aug_2026_AED_Bn": end_balance,
        "Change_AED_Bn": change,
        "Growth_pct": growth,
        "Contribution_pct": contribution
    })

resident_df = pd.DataFrame(resident_results)

print("\nRESIDENT DEPOSIT SEGMENT ANALYSIS")
print(resident_df.round(2).to_string(index=False))

print(
    "\nTOTAL RESIDENT DEPOSIT CHANGE:",
    round(total_resident_change, 2),
    "AED bn"
)

# Inspect non-resident deposit columns
print("\nNON-RESIDENT DEPOSIT COLUMNS")

non_resident_columns = [
    col for col in df.columns
    if "non_resident" in col.lower() and "deposit" in col.lower()
]

print(non_resident_columns)

# Define non-resident deposit segments
non_resident_segments = {
    "Corporate": "Non_Resident_Corporate_Deposits_AED_Bn",
    "OFCs": "Non_Resident_Other_Financial_Corporations_Deposits_AED_Bn",
    "Government Non-Commercial": "Non_Resident_Government_Non_Commercial_Deposits_AED_Bn",
    "Individuals": "Non_Resident_Individual_Deposits_AED_Bn"
}

# Calculate total non-resident deposit change
total_non_resident_change = (
    aug_2026["Non_Resident_Deposits_AED_Bn"]
    - aug_2025["Non_Resident_Deposits_AED_Bn"]
)

# Calculate segment results
non_resident_results = []

for segment, column in non_resident_segments.items():
    start_balance = aug_2025[column]
    end_balance = aug_2026[column]

    change = end_balance - start_balance
    growth = (change / start_balance) * 100
    contribution = (change / total_non_resident_change) * 100

    non_resident_results.append({
        "Segment": segment,
        "Aug_2025_AED_Bn": start_balance,
        "Aug_2026_AED_Bn": end_balance,
        "Change_AED_Bn": change,
        "Growth_pct": growth,
        "Contribution_pct": contribution
    })

non_resident_df = pd.DataFrame(non_resident_results)

print("\nNON-RESIDENT DEPOSIT SEGMENT ANALYSIS")
print(non_resident_df.round(2).to_string(index=False))

print(
    "\nTOTAL NON-RESIDENT DEPOSIT CHANGE:",
    round(total_non_resident_change, 2),
    "AED bn"
)

# Compare funding and liquidity indicators
liquidity_indicators = {
    "LSRR": "Lending_to_Stable_Resources_Ratio",
    "ELAR": "Eligible_Liquid_Assets_Ratio"
}

# Store results
liquidity_results = []

# Calculate August 2025 and August 2026 values
for indicator, column in liquidity_indicators.items():

    start_value = aug_2025[column]
    end_value = aug_2026[column]

    # Convert ratios to percentages
    start_pct = start_value * 100
    end_pct = end_value * 100

    # Calculate percentage-point change
    change_pp = end_pct - start_pct

    liquidity_results.append({
        "Indicator": indicator,
        "Aug_2025_pct": start_pct,
        "Aug_2026_pct": end_pct,
        "Change_pp": change_pp
    })

# Create results DataFrame
liquidity_df = pd.DataFrame(liquidity_results)

# Display results
print("\nFUNDING AND LIQUIDITY INDICATORS")
print(liquidity_df.round(2).to_string(index=False))

# Inspect main banking indicators
print("\nMAIN BANKING INDICATOR COLUMNS")

main_indicators = [
    col for col in df.columns
    if any(term in col.lower() for term in [
        "gross_bank_assets",
        "gross_credit",
        "domestic_credit",
        "foreign_credit",
        "bank_deposits",
        "resident_deposits",
        "non_resident_deposits"
    ])
]

print(main_indicators)

# Compare main banking indicators: August 2025 vs August 2026

period_indicators = {
    "Gross Bank Assets": "Gross_Bank_Assets_AED_Bn",
    "Gross Credit": "Gross_Credit_AED_Bn",
    "Domestic Credit": "Domestic_Credit_AED_Bn",
    "Foreign Credit": "Foreign_Credit_AED_Bn",
    "Bank Deposits": "Bank_Deposits_AED_Bn",
    "Resident Deposits": "Resident_Deposits_AED_Bn",
    "Non-Resident Deposits": "Non_Resident_Deposits_AED_Bn"
}

period_results = []

for indicator, column in period_indicators.items():

    start_value = aug_2025[column]
    end_value = aug_2026[column]

    change = end_value - start_value
    growth_pct = (change / start_value) * 100

    period_results.append({
        "Indicator": indicator,
        "Aug_2025_AED_Bn": start_value,
        "Aug_2026_AED_Bn": end_value,
        "Change_AED_Bn": change,
        "Growth_pct": growth_pct
    })

# Add funding and liquidity ratios
ratio_indicators = {
    "LSRR": "Lending_to_Stable_Resources_Ratio",
    "ELAR": "Eligible_Liquid_Assets_Ratio"
}

for indicator, column in ratio_indicators.items():

    start_value = aug_2025[column] * 100
    end_value = aug_2026[column] * 100

    change_pp = end_value - start_value

    period_results.append({
        "Indicator": indicator,
        "Aug_2025_AED_Bn": start_value,
        "Aug_2026_AED_Bn": end_value,
        "Change_AED_Bn": change_pp,
        "Growth_pct": np.nan
    })

# Create comparison table
period_comparison = pd.DataFrame(period_results)

# Rename columns to reflect both balances and ratios
period_comparison = period_comparison.rename(columns={
    "Aug_2025_AED_Bn": "Aug_2025_Value",
    "Aug_2026_AED_Bn": "Aug_2026_Value",
    "Change_AED_Bn": "Change"
})

# Round numerical columns
numeric_columns = period_comparison.select_dtypes(include="number").columns
period_comparison[numeric_columns] = (
    period_comparison[numeric_columns].round(2)
)

# Display results
print("\nAUGUST 2025 VS AUGUST 2026 PERIOD COMPARISON")
print(period_comparison.to_string(index=False))

# Identify notable monthly movements

movement_columns = [
    "Reporting_Month",
    "Assets_Growth_pct",
    "Credit_Growth_pct",
    "Deposits_Growth_pct",
    "Credit_Deposit_Growth_Gap_pp"
]

movement_results = df[movement_columns].copy()

# Round numerical columns
numeric_columns = movement_results.select_dtypes(
    include="number"
).columns

movement_results[numeric_columns] = (
    movement_results[numeric_columns].round(2)
)

print("\nMONTHLY MOVEMENT ANALYSIS")
print(movement_results.to_string(index=False))

# Identify the largest monthly movements
print("\nLARGEST MONTHLY MOVEMENTS")

for column in [
    "Assets_Growth_pct",
    "Credit_Growth_pct",
    "Deposits_Growth_pct"
]:
    max_index = df[column].idxmax()
    min_index = df[column].idxmin()

    print(f"\n{column}")
    print(
        "Highest:",
        df.loc[max_index, "Reporting_Month"].date(),
        round(df.loc[max_index, column], 2), "%"
    )
    print(
        "Lowest:",
        df.loc[min_index, "Reporting_Month"].date(),
        round(df.loc[min_index, column], 2), "%"
    )

                                      # Banking sector indexed trend analysis

trend_columns = {
    "Gross Bank Assets": "Gross_Bank_Assets_AED_Bn",
    "Gross Credit": "Gross_Credit_AED_Bn",
    "Bank Deposits": "Bank_Deposits_AED_Bn"
}

# Create indexed values (August 2025 = 100)
trend_df = df[["Reporting_Month"]].copy()

for label, column in trend_columns.items():
    base_value = df[column].iloc[0]

    trend_df[label] = (df[column] / base_value) * 100

# Create the line chart
plt.figure(figsize=(12, 6))

for label in trend_columns:
    plt.plot(
        trend_df["Reporting_Month"],
        trend_df[label],
        marker="o",
        label=label
    )

plt.title("UAE Banking Sector Growth Trends")
plt.xlabel("Reporting Month")
plt.ylabel("Index (August 2025 = 100)")
plt.legend()
plt.grid(True, alpha=0.3)
                                  # Display reporting dates clearly
tick_positions = trend_df["Reporting_Month"].iloc[::2].tolist()

if tick_positions[-1] != trend_df["Reporting_Month"].iloc[-1]:
    tick_positions.append(trend_df["Reporting_Month"].iloc[-1])

plt.xticks(
    tick_positions,
    [date.strftime("%b %Y") for date in tick_positions],
    rotation=45
)
plt.tight_layout()

# Save chart
plt.savefig(
    "outputs/01_banking_sector_indexed_trends.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

                                    # Monthly credit growth vs deposit growth

plt.figure(figsize=(12, 6))

plt.plot(
    df["Reporting_Month"],
    df["Credit_Growth_pct"],
    marker="o",
    label="Credit Growth"
)

plt.plot(
    df["Reporting_Month"],
    df["Deposits_Growth_pct"],
    marker="o",
    label="Deposit Growth"
)

# Add zero-growth reference line
plt.axhline(y=0, linestyle="--", linewidth=1)

plt.title("Monthly Credit Growth vs Deposit Growth")
plt.xlabel("Reporting Month")
plt.ylabel("Month-over-Month Growth (%)")
plt.legend()
plt.grid(True, alpha=0.3)

# Use clear reporting-date labels
tick_positions = df["Reporting_Month"].iloc[::2].tolist()

if tick_positions[-1] != df["Reporting_Month"].iloc[-1]:
    tick_positions.append(df["Reporting_Month"].iloc[-1])

plt.xticks(
    tick_positions,
    [date.strftime("%b %Y") for date in tick_positions],
    rotation=45
)

plt.tight_layout()

# Save chart
plt.savefig(
    "outputs/02_credit_vs_deposit_growth.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

                                      # Domestic credit growth contribution by segment

segments = {
    "Government": "Domestic_Credit_Government_AED_Bn",
    "GREs": "Domestic_Credit_GREs_AED_Bn",
    "Corporate": "Domestic_Credit_Corporate_AED_Bn",
    "Individuals": "Domestic_Credit_Individual_AED_Bn",
    "OFCs": "Domestic_Credit_Other_Financial_Corporations_AED_Bn"
}

segment_contributions = {}

total_domestic_credit_change = (
    aug_2026["Domestic_Credit_AED_Bn"]
    - aug_2025["Domestic_Credit_AED_Bn"]
)

for segment, column in segments.items():

    change = aug_2026[column] - aug_2025[column]

    contribution_pct = (
        change / total_domestic_credit_change
    ) * 100

    segment_contributions[segment] = contribution_pct

# Create chart
plt.figure(figsize=(10, 6))

plt.barh(
    list(segment_contributions.keys()),
    list(segment_contributions.values())
)

plt.title("Contribution to Domestic Credit Growth")
plt.xlabel("Contribution to Total Growth (%)")
plt.ylabel("Credit Segment")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

# Save chart
plt.savefig(
    "outputs/03_domestic_credit_contribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

                                     # Resident vs non-resident deposit growth contribution

resident_change = (
    aug_2026["Resident_Deposits_AED_Bn"]
    - aug_2025["Resident_Deposits_AED_Bn"]
)

non_resident_change = (
    aug_2026["Non_Resident_Deposits_AED_Bn"]
    - aug_2025["Non_Resident_Deposits_AED_Bn"]
)

total_deposit_change = (
    aug_2026["Bank_Deposits_AED_Bn"]
    - aug_2025["Bank_Deposits_AED_Bn"]
)

deposit_contributions = {
    "Resident": resident_change / total_deposit_change * 100,
    "Non-Resident": non_resident_change / total_deposit_change * 100
}

plt.figure(figsize=(9, 5))

bars = plt.bar(
    deposit_contributions.keys(),
    deposit_contributions.values()
)

plt.title("Contribution to Total Deposit Growth")
plt.xlabel("Deposit Category")
plt.ylabel("Contribution (%)")
plt.grid(axis="y", alpha=0.3)

# Display percentage labels
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:.2f}%",
        ha="center",
        va="bottom"
    )

plt.tight_layout()

plt.savefig(
    "outputs/04_resident_vs_nonresident_deposits.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

                                 # Resident deposit growth contribution by segment

resident_segments = {
    "Corporate": "Resident_Corporate_Deposits_AED_Bn",
    "GREs": "Resident_GREs_Deposits_AED_Bn",
    "Individuals": "Resident_Individual_Deposits_AED_Bn",
    "Government": "Resident_Government_Deposits_AED_Bn",
    "OFCs": "Resident_Other_Financial_Corporations_Deposits_AED_Bn"
}

resident_contributions = {}

for segment, column in resident_segments.items():

    change = aug_2026[column] - aug_2025[column]

    contribution_pct = (
        change / resident_change
    ) * 100

    resident_contributions[segment] = contribution_pct

# Sort segments by contribution
resident_contributions = dict(
    sorted(
        resident_contributions.items(),
        key=lambda item: item[1],
        reverse=True
    )
)

plt.figure(figsize=(10, 6))

bars = plt.barh(
    list(resident_contributions.keys()),
    list(resident_contributions.values())
)

plt.title("Contribution to Resident Deposit Growth")
plt.xlabel("Contribution to Resident Deposit Growth (%)")
plt.ylabel("Resident Deposit Segment")
plt.gca().invert_yaxis()
plt.grid(axis="x", alpha=0.3)

# Add percentage labels
for bar in bars:
    width = bar.get_width()
    plt.text(
        width,
        bar.get_y() + bar.get_height() / 2,
        f" {width:.2f}%",
        va="center"
    )

plt.tight_layout()

plt.savefig(
    "outputs/05_resident_deposit_composition.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

                                  # Non-resident deposit growth contribution by segment

nonresident_segments = {
    "Corporate": "Non_Resident_Corporate_Deposits_AED_Bn",
    "OFCs": "Non_Resident_Other_Financial_Corporations_Deposits_AED_Bn",
    "Government": "Non_Resident_Government_Non_Commercial_Deposits_AED_Bn",
    "Individuals": "Non_Resident_Individual_Deposits_AED_Bn"
}

nonresident_contributions = {}

for segment, column in nonresident_segments.items():

    change = aug_2026[column] - aug_2025[column]

    contribution_pct = (
        change / non_resident_change
    ) * 100

    nonresident_contributions[segment] = contribution_pct

# Sort segments by contribution
nonresident_contributions = dict(
    sorted(
        nonresident_contributions.items(),
        key=lambda item: item[1],
        reverse=True
    )
)

plt.figure(figsize=(10, 6))

bars = plt.barh(
    list(nonresident_contributions.keys()),
    list(nonresident_contributions.values())
)

plt.title("Contribution to Non-Resident Deposit Growth")
plt.xlabel("Contribution to Non-Resident Deposit Growth (%)")
plt.ylabel("Non-Resident Deposit Segment")
plt.gca().invert_yaxis()
plt.axvline(x=0, linewidth=1)
plt.grid(axis="x", alpha=0.3)

for bar in bars:
    width = bar.get_width()

    plt.text(
        width,
        bar.get_y() + bar.get_height() / 2,
        f" {width:.2f}%",
        va="center"
    )

plt.tight_layout()

plt.savefig(
    "outputs/06_nonresident_deposit_composition.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

                                      # Funding and liquidity indicators over time

fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

# LSRR trend
axes[0].plot(
    df["Reporting_Month"],
    df["Lending_to_Stable_Resources_Ratio"] * 100,
    marker="o"
)

axes[0].set_title("Lending to Stable Resources Ratio (LSRR)")
axes[0].set_ylabel("Ratio (%)")
axes[0].grid(True, alpha=0.3)

# ELAR trend
axes[1].plot(
    df["Reporting_Month"],
    df["Eligible_Liquid_Assets_Ratio"] * 100,
    marker="o"
)

axes[1].set_title("Eligible Liquid Assets Ratio (ELAR)")
axes[1].set_xlabel("Reporting Month")
axes[1].set_ylabel("Ratio (%)")
axes[1].grid(True, alpha=0.3)

# Clear reporting-date labels
tick_positions = df["Reporting_Month"].iloc[::2].tolist()

if tick_positions[-1] != df["Reporting_Month"].iloc[-1]:
    tick_positions.append(df["Reporting_Month"].iloc[-1])

axes[1].set_xticks(tick_positions)
axes[1].set_xticklabels(
    [date.strftime("%b %Y") for date in tick_positions],
    rotation=45
)

plt.suptitle("UAE Banking Funding and Liquidity Indicators")
plt.tight_layout()

plt.savefig(
    "outputs/07_funding_and_liquidity_trends.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

                                           # Export selected analysis results

period_comparison.to_csv(
    "outputs/period_comparison.csv",
    index=False
)

movement_results.to_csv(
    "outputs/monthly_movement_analysis.csv",
    index=False
)

monthly_results.to_csv(
    "outputs/monthly_banking_trends.csv",
    index=False
)

print("\nANALYSIS EXPORTS")
print("Successfully exported:")
print("- period_comparison.csv")
print("- monthly_movement_analysis.csv")
print("- monthly_banking_trends.csv")

#===================================== Final dataset validation =============================================

print("\nFINAL PYTHON VALIDATION")

# 1. Dataset size
print("\nDATASET SIZE")
print("Records:", len(df))
print("Columns:", len(df.columns))

# 2. Unique reporting months
print("\nREPORTING MONTH VALIDATION")
print("Unique months:", df["Reporting_Month"].nunique())
print("Chronological order:",
      df["Reporting_Month"].is_monotonic_increasing)
print("Duplicate months:",
      df["Reporting_Month"].duplicated().sum())

# 3. Missing values
print("\nMISSING VALUE VALIDATION")
print("Total missing values:", df.isnull().sum().sum())

# 4. Reconciliation checks
reconciliation_columns = [
    "Credit_Reconciliation_Diff",
    "Domestic_Credit_Component_Diff",
    "Resident_Deposit_Reconciliation_Diff",
    "Non_Resident_Deposit_Reconciliation_Diff",
    "Total_Deposit_Reconciliation_Diff"
]

print("\nRECONCILIATION VALIDATION")

for column in reconciliation_columns:
    errors = (df[column].abs() > 0.000001).sum()
    print(f"{column}: {errors} errors")

# 5. Release status
print("\nRELEASE STATUS")
print(df["Release_Status"].value_counts())

# 6. Final reporting period
print("\nREPORTING PERIOD")
print("From:", df["Reporting_Month"].min().date())
print("To:", df["Reporting_Month"].max().date())

print("\nFINAL VALIDATION COMPLETED")