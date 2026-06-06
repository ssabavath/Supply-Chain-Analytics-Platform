USE supply_chain_db;

-- 1. Total revenue, cost and profit
SELECT
    SUM(Revenue) AS Total_Revenue,
    SUM(Total_Cost) AS Total_Cost,
    SUM(Profit) AS Total_Profit
FROM supply_chain_data;

-- 2. Demand by product
SELECT
    Product,
    SUM(Demand) AS Total_Demand
FROM supply_chain_data
GROUP BY Product
ORDER BY Total_Demand DESC;

-- 3. Inventory value by warehouse
SELECT
    Warehouse,
    SUM(Inventory_Value) AS Inventory_Value
FROM supply_chain_data
GROUP BY Warehouse
ORDER BY Inventory_Value DESC;

-- 4. Stockout risk products
SELECT
    Product,
    COUNT(*) AS High_Risk_Count
FROM supply_chain_data
WHERE Stockout_Risk = 'High'
GROUP BY Product
ORDER BY High_Risk_Count DESC;

-- 5. Supplier performance
SELECT
    Supplier,
    ROUND(AVG(Service_Level) * 100, 2) AS Service_Level_Percentage,
    ROUND(AVG(Lead_Time_Days), 2) AS Avg_Lead_Time
FROM supply_chain_data
GROUP BY Supplier
ORDER BY Service_Level_Percentage DESC;

-- 6. Monthly revenue trend
SELECT
    Month,
    SUM(Revenue) AS Monthly_Revenue,
    SUM(Profit) AS Monthly_Profit
FROM supply_chain_data
GROUP BY Month
ORDER BY Month;

-- 7. Products needing reorder
SELECT
    Product,
    Warehouse,
    Demand,
    Inventory,
    Reorder_Point
FROM supply_chain_data
WHERE Inventory < Reorder_Point
ORDER BY Reorder_Point DESC;