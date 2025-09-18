# Sales Performance Dashboard Project

# Step 1: Import Libraries
import pandas as pd
import matplotlib.pyplot as plt

# Step 2: Load Dataset
df = pd.read_csv("sales_data.csv")   # Excel file load
df['date'] = pd.to_datetime(df['date'])  # Date ko datetime format me convert

# Step 3: Explore Data
print("=== Data Info ===")
print(df.info())

print("\n=== Summary Statistics ===")
print(df.describe())

print("\n=== Missing Values ===")
print(df.isnull().sum())

# Step 4: Monthly Sales Trend
df['month'] = df['date'].dt.to_period('M')
monthly_sales = df.groupby('month')['revenue'].sum()

plt.figure(figsize=(8,4))
monthly_sales.index = monthly_sales.index.to_timestamp()
monthly_sales.plot(marker='o')
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

# Step 5: Sales by Product
product_sales = df.groupby('product')['revenue'].sum().sort_values(ascending=False)

plt.figure(figsize=(8,4))
product_sales.plot(kind='bar')
plt.title("Sales by Product (Total Revenue)")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

# Step 6: Sales by Region
region_sales = df.groupby('region')['revenue'].sum().sort_values(ascending=False)

plt.figure(figsize=(8,4))
region_sales.plot(kind='bar')
plt.title("Sales by Region (Total Revenue)")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

# Step 7: Top 5 Sales Days
top5 = df.nlargest(5, 'revenue')[['date','revenue']].set_index('date')

plt.figure(figsize=(8,4))
top5['revenue'].plot(kind='bar')
plt.title("Top 5 Sales Days")
plt.xlabel("Date")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()
