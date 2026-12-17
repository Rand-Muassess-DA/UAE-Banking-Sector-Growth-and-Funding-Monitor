
-- ========================================================= --
-- Verifying the data -- 
-- ========================================================= --
SELECT COUNT(*) AS total_months
FROM banking_monthly;

SELECT COUNT(*) AS total_variables
FROM data_dictionary;

SELECT *
FROM banking_monthly
LIMIT 5;

SELECT *
FROM data_dictionary
LIMIT 5;

SELECT
    Reporting_Month,
    COUNT(*) AS month_count
FROM banking_monthly
GROUP BY Reporting_Month
HAVING COUNT(*) > 1;

SELECT
    COUNT(*) AS total_rows,
    SUM(CASE WHEN Reporting_Month IS NULL THEN 1 ELSE 0 END) AS missing_months,
    SUM(CASE WHEN Gross_Bank_Assets_AED_Bn IS NULL THEN 1 ELSE 0 END) AS missing_assets,
    SUM(CASE WHEN Gross_Credit_AED_Bn IS NULL THEN 1 ELSE 0 END) AS missing_credit,
    SUM(CASE WHEN Domestic_Credit_AED_Bn IS NULL THEN 1 ELSE 0 END) AS missing_domestic_credit,
    SUM(CASE WHEN Foreign_Credit_AED_Bn IS NULL THEN 1 ELSE 0 END) AS missing_foreign_credit,
    SUM(CASE WHEN Bank_Deposits_AED_Bn IS NULL THEN 1 ELSE 0 END) AS missing_deposits
FROM banking_monthly;

SELECT
    typeof(Gross_Bank_Assets_AED_Bn) AS assets_type,
    typeof(Gross_Credit_AED_Bn) AS credit_type,
    typeof(Domestic_Credit_AED_Bn) AS domestic_credit_type,
    typeof(Foreign_Credit_AED_Bn) AS foreign_credit_type,
    typeof(Bank_Deposits_AED_Bn) AS deposits_type
FROM banking_monthly
LIMIT 1;

SELECT
    Reporting_Month,
    Gross_Credit_AED_Bn,
    Domestic_Credit_AED_Bn,
    Foreign_Credit_AED_Bn,
    ROUND(
        Gross_Credit_AED_Bn
        - Domestic_Credit_AED_Bn
        - Foreign_Credit_AED_Bn,
        6
    ) AS reconciliation_difference
FROM banking_monthly;

PRAGMA table_info(banking_monthly);
-- =============================================================== --
-- Monthly Banking Sector Trends -- 
-- =============================================================== --

SELECT
    Reporting_Month,

    Gross_Bank_Assets_AED_Bn,
    ROUND(
        Gross_Bank_Assets_AED_Bn
        - LAG(Gross_Bank_Assets_AED_Bn)
          OVER (ORDER BY Reporting_Month),
        6
    ) AS Assets_Change_AED_Bn,

    ROUND(
        (
            Gross_Bank_Assets_AED_Bn
            / LAG(Gross_Bank_Assets_AED_Bn)
              OVER (ORDER BY Reporting_Month) - 1
        ) * 100,
        4
    ) AS Assets_MoM_Growth_Pct,

    Gross_Credit_AED_Bn,
    ROUND(
        Gross_Credit_AED_Bn
        - LAG(Gross_Credit_AED_Bn)
          OVER (ORDER BY Reporting_Month),
        6
    ) AS Credit_Change_AED_Bn,

    ROUND(
        (
            Gross_Credit_AED_Bn
            / LAG(Gross_Credit_AED_Bn)
              OVER (ORDER BY Reporting_Month) - 1
        ) * 100,
        4
    ) AS Credit_MoM_Growth_Pct,

    Bank_Deposits_AED_Bn,
    ROUND(
        Bank_Deposits_AED_Bn
        - LAG(Bank_Deposits_AED_Bn)
          OVER (ORDER BY Reporting_Month),
        6
    ) AS Deposits_Change_AED_Bn,

    ROUND(
        (
            Bank_Deposits_AED_Bn
            / LAG(Bank_Deposits_AED_Bn)
              OVER (ORDER BY Reporting_Month) - 1
        ) * 100,
        4
    ) AS Deposits_MoM_Growth_Pct,

    ROUND(
        (
            Gross_Credit_AED_Bn
            / LAG(Gross_Credit_AED_Bn)
              OVER (ORDER BY Reporting_Month)
            -
            Bank_Deposits_AED_Bn
            / LAG(Bank_Deposits_AED_Bn)
              OVER (ORDER BY Reporting_Month)
        ) * 100,
        4
    ) AS Credit_Deposit_Growth_Gap_Pp

FROM banking_monthly
ORDER BY Reporting_Month;
-- =========================================================== --
-- DOMESTIC CREDIT SEGMENT ANALYSIS --
-- ========================================================== --

WITH Segment_Comparison AS (

    SELECT
        'Government' AS Credit_Segment,
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Domestic_Credit_Government_AED_Bn END) AS Aug_2025,
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Domestic_Credit_Government_AED_Bn END) AS Aug_2026
    FROM banking_monthly

    UNION ALL

    SELECT
        'GREs',
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Domestic_Credit_GREs_AED_Bn END),
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Domestic_Credit_GREs_AED_Bn END)
    FROM banking_monthly

    UNION ALL

    SELECT
        'Corporate',
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Domestic_Credit_Corporate_AED_Bn END),
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Domestic_Credit_Corporate_AED_Bn END)
    FROM banking_monthly

    UNION ALL

    SELECT
        'Individual',
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Domestic_Credit_Individual_AED_Bn END),
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Domestic_Credit_Individual_AED_Bn END)
    FROM banking_monthly

    UNION ALL

    SELECT
        'Other Financial Corporations',
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Domestic_Credit_Other_Financial_Corporations_AED_Bn END),
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Domestic_Credit_Other_Financial_Corporations_AED_Bn END)
    FROM banking_monthly
),

Domestic_Credit_Growth AS (
    SELECT
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Domestic_Credit_AED_Bn END)
        -
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Domestic_Credit_AED_Bn END) AS Total_Change
    FROM banking_monthly
)

SELECT
    Credit_Segment,
    ROUND(Aug_2025, 3) AS Aug_2025_AED_Bn,
    ROUND(Aug_2026, 3) AS Aug_2026_AED_Bn,

    ROUND(Aug_2026 - Aug_2025, 3)
        AS Change_AED_Bn,

    ROUND(
        (Aug_2026 / Aug_2025 - 1) * 100,
        2
    ) AS Growth_Pct,

    ROUND(
        (Aug_2026 - Aug_2025)
        / Total_Change * 100,
        2
    ) AS Contribution_to_Domestic_Credit_Growth_Pct

FROM Segment_Comparison
CROSS JOIN Domestic_Credit_Growth
ORDER BY Change_AED_Bn DESC;

-- ==========================================================
-- DEPOSIT COMPONENT RECONCILIATION --
-- ==========================================================

SELECT
    Reporting_Month,

    ROUND(
        Resident_Deposits_AED_Bn
        - (
            Resident_Corporate_Deposits_AED_Bn
            + Resident_Individual_Deposits_AED_Bn
            + Resident_Government_Deposits_AED_Bn
            + Resident_GREs_Deposits_AED_Bn
            + Resident_Other_Financial_Corporations_Deposits_AED_Bn
        ), 6
    ) AS Resident_Difference,

    ROUND(
        Non_Resident_Deposits_AED_Bn
        - (
            Non_Resident_Corporate_Deposits_AED_Bn
            + Non_Resident_Individual_Deposits_AED_Bn
            + Non_Resident_Government_Non_Commercial_Deposits_AED_Bn
            + Non_Resident_Other_Financial_Corporations_Deposits_AED_Bn
        ), 6
    ) AS Non_Resident_Difference

FROM banking_monthly
ORDER BY Reporting_Month;

-- ==========================================================
-- RESIDENT VS NON-RESIDENT DEPOSIT GROWTH
-- ==========================================================

WITH Deposit_Comparison AS (

    SELECT
        'Resident' AS Deposit_Category,

        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Resident_Deposits_AED_Bn END) AS Aug_2025,

        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Resident_Deposits_AED_Bn END) AS Aug_2026

    FROM banking_monthly

    UNION ALL

    SELECT
        'Non-Resident',

        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Non_Resident_Deposits_AED_Bn END),

        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Non_Resident_Deposits_AED_Bn END)

    FROM banking_monthly
),

Total_Deposit_Growth AS (

    SELECT
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Bank_Deposits_AED_Bn END)
        -
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Bank_Deposits_AED_Bn END)
        AS Total_Change

    FROM banking_monthly
)

SELECT
    Deposit_Category,

    ROUND(Aug_2025, 3) AS Aug_2025_AED_Bn,

    ROUND(Aug_2026, 3) AS Aug_2026_AED_Bn,

    ROUND(Aug_2026 - Aug_2025, 3)
        AS Change_AED_Bn,

    ROUND(
        (Aug_2026 / Aug_2025 - 1) * 100,
        2
    ) AS Growth_Pct,

    ROUND(
        (Aug_2026 - Aug_2025)
        / Total_Change * 100,
        2
    ) AS Contribution_to_Total_Deposit_Growth_Pct

FROM Deposit_Comparison
CROSS JOIN Total_Deposit_Growth;

-- ==========================================================
-- RESIDENT DEPOSIT COMPOSITION ANALYSIS
-- ==========================================================

WITH Resident_Comparison AS (

    SELECT
        'Corporate' AS Deposit_Segment,
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Resident_Corporate_Deposits_AED_Bn END) AS Aug_2025,
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Resident_Corporate_Deposits_AED_Bn END) AS Aug_2026
    FROM banking_monthly

    UNION ALL

    SELECT
        'Individual',
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Resident_Individual_Deposits_AED_Bn END),
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Resident_Individual_Deposits_AED_Bn END)
    FROM banking_monthly

    UNION ALL

    SELECT
        'Government',
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Resident_Government_Deposits_AED_Bn END),
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Resident_Government_Deposits_AED_Bn END)
    FROM banking_monthly

    UNION ALL

    SELECT
        'GREs',
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Resident_GREs_Deposits_AED_Bn END),
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Resident_GREs_Deposits_AED_Bn END)
    FROM banking_monthly

    UNION ALL

    SELECT
        'Other Financial Corporations',
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Resident_Other_Financial_Corporations_Deposits_AED_Bn END),
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Resident_Other_Financial_Corporations_Deposits_AED_Bn END)
    FROM banking_monthly
),

Total_Resident_Growth AS (

    SELECT
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Resident_Deposits_AED_Bn END)
        -
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Resident_Deposits_AED_Bn END)
        AS Total_Change
    FROM banking_monthly
)

SELECT
    Deposit_Segment,
    ROUND(Aug_2025, 3) AS Aug_2025_AED_Bn,
    ROUND(Aug_2026, 3) AS Aug_2026_AED_Bn,
    ROUND(Aug_2026 - Aug_2025, 3) AS Change_AED_Bn,

    ROUND(
        (Aug_2026 / Aug_2025 - 1) * 100,
        2
    ) AS Growth_Pct,

    ROUND(
        (Aug_2026 - Aug_2025) / Total_Change * 100,
        2
    ) AS Contribution_to_Resident_Deposit_Growth_Pct

FROM Resident_Comparison
CROSS JOIN Total_Resident_Growth
ORDER BY Change_AED_Bn DESC;

-- ==========================================================
-- NON-RESIDENT DEPOSIT COMPOSITION ANALYSIS
-- ==========================================================

WITH Non_Resident_Comparison AS (

    SELECT
        'Corporate' AS Deposit_Segment,
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Non_Resident_Corporate_Deposits_AED_Bn END) AS Aug_2025,
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Non_Resident_Corporate_Deposits_AED_Bn END) AS Aug_2026
    FROM banking_monthly

    UNION ALL

    SELECT
        'Individual',
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Non_Resident_Individual_Deposits_AED_Bn END),
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Non_Resident_Individual_Deposits_AED_Bn END)
    FROM banking_monthly

    UNION ALL

    SELECT
        'Government Non-Commercial',
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Non_Resident_Government_Non_Commercial_Deposits_AED_Bn END),
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Non_Resident_Government_Non_Commercial_Deposits_AED_Bn END)
    FROM banking_monthly

    UNION ALL

    SELECT
        'Other Financial Corporations',
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Non_Resident_Other_Financial_Corporations_Deposits_AED_Bn END),
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Non_Resident_Other_Financial_Corporations_Deposits_AED_Bn END)
    FROM banking_monthly
),

Total_Non_Resident_Growth AS (

    SELECT
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Non_Resident_Deposits_AED_Bn END)
        -
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Non_Resident_Deposits_AED_Bn END)
        AS Total_Change
    FROM banking_monthly
)

SELECT
    Deposit_Segment,
    ROUND(Aug_2025, 3) AS Aug_2025_AED_Bn,
    ROUND(Aug_2026, 3) AS Aug_2026_AED_Bn,
    ROUND(Aug_2026 - Aug_2025, 3) AS Change_AED_Bn,

    ROUND(
        (Aug_2026 / Aug_2025 - 1) * 100,
        2
    ) AS Growth_Pct,

    ROUND(
        (Aug_2026 - Aug_2025) / Total_Change * 100,
        2
    ) AS Contribution_to_Non_Resident_Deposit_Growth_Pct

FROM Non_Resident_Comparison
CROSS JOIN Total_Non_Resident_Growth
ORDER BY Change_AED_Bn DESC;

-- ==========================================================
-- FUNDING AND LIQUIDITY INDICATORS
-- ==========================================================

SELECT
    'Lending to Stable Resources Ratio' AS Indicator,

    ROUND(
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Lending_to_Stable_Resources_Ratio END) * 100,
        2
    ) AS Aug_2025_Pct,

    ROUND(
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Lending_to_Stable_Resources_Ratio END) * 100,
        2
    ) AS Aug_2026_Pct,

    ROUND(
        (
            MAX(CASE WHEN Reporting_Month = '2026-08-31'
                THEN Lending_to_Stable_Resources_Ratio END)
            -
            MAX(CASE WHEN Reporting_Month = '2025-08-31'
                THEN Lending_to_Stable_Resources_Ratio END)
        ) * 100,
        2
    ) AS Change_pp

FROM banking_monthly

UNION ALL

SELECT
    'Eligible Liquid Assets Ratio',

    ROUND(
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Eligible_Liquid_Assets_Ratio END) * 100,
        2
    ),

    ROUND(
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Eligible_Liquid_Assets_Ratio END) * 100,
        2
    ),

    ROUND(
        (
            MAX(CASE WHEN Reporting_Month = '2026-08-31'
                THEN Eligible_Liquid_Assets_Ratio END)
            -
            MAX(CASE WHEN Reporting_Month = '2025-08-31'
                THEN Eligible_Liquid_Assets_Ratio END)
        ) * 100,
        2
    )

FROM banking_monthly;

-- ==========================================================
-- OVERALL BANKING SECTOR PERIOD COMPARISON
-- ==========================================================

WITH Period_Comparison AS (

    SELECT
        'Gross Bank Assets' AS Banking_Metric,
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Gross_Bank_Assets_AED_Bn END) AS Aug_2025,
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Gross_Bank_Assets_AED_Bn END) AS Aug_2026
    FROM banking_monthly

    UNION ALL

    SELECT
        'Gross Credit',
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Gross_Credit_AED_Bn END),
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Gross_Credit_AED_Bn END)
    FROM banking_monthly

    UNION ALL

    SELECT
        'Domestic Credit',
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Domestic_Credit_AED_Bn END),
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Domestic_Credit_AED_Bn END)
    FROM banking_monthly

    UNION ALL

    SELECT
        'Foreign Credit',
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Foreign_Credit_AED_Bn END),
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Foreign_Credit_AED_Bn END)
    FROM banking_monthly

    UNION ALL

    SELECT
        'Bank Deposits',
        MAX(CASE WHEN Reporting_Month = '2025-08-31'
            THEN Bank_Deposits_AED_Bn END),
        MAX(CASE WHEN Reporting_Month = '2026-08-31'
            THEN Bank_Deposits_AED_Bn END)
    FROM banking_monthly
)

SELECT
    Banking_Metric,
    ROUND(Aug_2025, 3) AS Aug_2025_AED_Bn,
    ROUND(Aug_2026, 3) AS Aug_2026_AED_Bn,
    ROUND(Aug_2026 - Aug_2025, 3) AS Change_AED_Bn,
    ROUND((Aug_2026 / Aug_2025 - 1) * 100, 2) AS Growth_Pct

FROM Period_Comparison
ORDER BY Growth_Pct DESC;

-- ==========================================================
-- FINAL DATABASE VALIDATION
-- ==========================================================

SELECT
    COUNT(*) AS Total_Records,
    COUNT(DISTINCT Reporting_Month) AS Unique_Months,
    MIN(Reporting_Month) AS First_Month,
    MAX(Reporting_Month) AS Last_Month,

    SUM(CASE
        WHEN Gross_Bank_Assets_AED_Bn IS NULL
          OR Gross_Credit_AED_Bn IS NULL
          OR Domestic_Credit_AED_Bn IS NULL
          OR Foreign_Credit_AED_Bn IS NULL
          OR Bank_Deposits_AED_Bn IS NULL
        THEN 1 ELSE 0
    END) AS Missing_Key_Values,

    SUM(CASE
        WHEN ABS(Credit_Reconciliation_Diff) > 0.000001
        THEN 1 ELSE 0
    END) AS Credit_Reconciliation_Errors,

    SUM(CASE
        WHEN ABS(Total_Deposit_Reconciliation_Diff) > 0.000001
        THEN 1 ELSE 0
    END) AS Deposit_Reconciliation_Errors

FROM banking_monthly;