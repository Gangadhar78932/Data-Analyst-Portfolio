-- 1. Client count, deposits and loans by nationality
SELECT
    Nationality,
    COUNT(DISTINCT "Client ID") AS Client_Count,
    ROUND(SUM("Bank Deposits"), 2) AS Total_Deposits,
    ROUND(SUM("Bank Loans"), 2) AS Total_Loans
FROM banking_clients
GROUP BY Nationality
ORDER BY Client_Count DESC;

-- 2. Clients and deposits by loyalty classification
SELECT
    "Loyalty Classification",
    COUNT(DISTINCT "Client ID") AS Client_Count,
    ROUND(SUM("Bank Deposits"), 2) AS Total_Deposits
FROM banking_clients
GROUP BY "Loyalty Classification"
ORDER BY Total_Deposits DESC;

-- 3. Top 10 clients by bank deposits
SELECT
    "Client ID",
    Nationality,
    ROUND("Bank Deposits", 2) AS Bank_Deposits
FROM banking_clients
ORDER BY "Bank Deposits" DESC
LIMIT 10;

-- 4. Average income by fee structure
SELECT
    "Fee Structure",
    ROUND(AVG("Estimated Income"), 2) AS Average_Income,
    COUNT(*) AS Client_Count
FROM banking_clients
GROUP BY "Fee Structure"
ORDER BY Average_Income DESC
