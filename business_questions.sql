-- Task 2 business questions and SQL queries

-- Top Customers By Purchase
SELECT Customer_ID, Name, Purchase_Amount
        FROM customers
        ORDER BY Purchase_Amount DESC
        LIMIT 5;

-- Average Purchase By Gender
SELECT Gender,
               ROUND(AVG(Purchase_Amount), 2) AS Avg_Purchase,
               COUNT(*) AS Customer_Count
        FROM customers
        GROUP BY Gender
        ORDER BY Avg_Purchase DESC;

-- Salary Band Performance
SELECT
            CASE
                WHEN Salary < 45000 THEN 'Low'
                WHEN Salary < 60000 THEN 'Medium'
                ELSE 'High'
            END AS Salary_Band,
            COUNT(*) AS Customers,
            ROUND(AVG(Purchase_Amount), 2) AS Avg_Purchase
        FROM customers
        GROUP BY Salary_Band
        ORDER BY Avg_Purchase DESC;

-- Join Year Trend
SELECT SUBSTR(Join_Date, 1, 4) AS Join_Year,
               COUNT(*) AS Customers_Joined,
               ROUND(AVG(Purchase_Amount), 2) AS Avg_Purchase
        FROM customers
        GROUP BY Join_Year
        ORDER BY Join_Year;

-- Tenure Purchase Relationship
SELECT
            CASE
                WHEN Tenure_Days < 1300 THEN 'Recent'
                WHEN Tenure_Days < 1800 THEN 'Established'
                ELSE 'Long-term'
            END AS Tenure_Segment,
            COUNT(*) AS Customers,
            ROUND(AVG(Purchase_Amount), 2) AS Avg_Purchase
        FROM customers
        GROUP BY Tenure_Segment
        ORDER BY Avg_Purchase DESC;
