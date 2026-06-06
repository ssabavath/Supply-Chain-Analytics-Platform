import pandas as pd
import numpy as np

np.random.seed(42)

products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones", "Printer", "Tablet"]
warehouses = ["Hamburg", "Berlin", "Munich", "Frankfurt"]
suppliers = ["Supplier A", "Supplier B", "Supplier C"]

rows = 500

data = pd.DataFrame({
    "Order_ID": range(1001, 1001 + rows),
    "Order_Date": pd.date_range(start="2024-01-01", periods=rows, freq="D"),
    "Product": np.random.choice(products, rows),
    "Warehouse": np.random.choice(warehouses, rows),
    "Supplier": np.random.choice(suppliers, rows),
    "Demand": np.random.randint(20, 300, rows),
    "Inventory": np.random.randint(10, 500, rows),
    "Lead_Time_Days": np.random.randint(2, 20, rows),
    "Unit_Cost": np.random.randint(10, 500, rows),
    "Selling_Price": np.random.randint(50, 800, rows),
    "Transportation_Cost": np.random.randint(20, 200, rows),
    "On_Time_Delivery": np.random.choice(["Yes", "No"], rows, p=[0.82, 0.18])
})

# Save raw data
data.to_csv("data/raw_supply_chain_data.csv", index=False)

# Data cleaning
df = data.copy()

df.drop_duplicates(inplace=True)
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# KPI columns
df["Revenue"] = df["Demand"] * df["Selling_Price"]
df["Total_Cost"] = (df["Demand"] * df["Unit_Cost"]) + df["Transportation_Cost"]
df["Profit"] = df["Revenue"] - df["Total_Cost"]
df["Inventory_Value"] = df["Inventory"] * df["Unit_Cost"]
df["Stockout_Risk"] = np.where(df["Inventory"] < df["Demand"], "High", "Low")
df["Service_Level"] = np.where(df["On_Time_Delivery"] == "Yes", 1, 0)

# Inventory Turnover
df["Inventory_Turnover"] = df["Demand"] / df["Inventory"]

# Safety Stock simple formula
df["Safety_Stock"] = (df["Demand"] * df["Lead_Time_Days"]) * 0.10

# Reorder Point
df["Reorder_Point"] = (df["Demand"] * df["Lead_Time_Days"]) + df["Safety_Stock"]

# Month column
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

# Save cleaned data
df.to_csv("data/cleaned_supply_chain_data.csv", index=False)

print("Raw and cleaned datasets created successfully.")
print(df.head())