import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset (replace with your dataset path)
data = pd.read_csv("supermarket_sales.csv")

# Preview dataset
print("First 5 rows:")
print(data.head())

# ----------------------
# Basic Cleaning
# ----------------------
print("\nChecking for null values:")
print(data.isnull().sum())

# Rename columns for easier use
data.columns = [c.strip().replace(" ", "_").lower() for c in data.columns]

# ----------------------
# Analysis
# ----------------------
# 1. Total sales by product line
sales_by_product = data.groupby("product_line")["total"].sum().sort_values(ascending=False)
print("\nSales by product line:")
print(sales_by_product)

# 2. Revenue by city
revenue_by_city = data.groupby("city")["total"].sum().sort_values(ascending=False)
print("\nRevenue by city:")
print(revenue_by_city)

# 3. Average rating per branch
avg_rating_branch = data.groupby("branch")["rating"].mean()
print("\nAverage rating per branch:")
print(avg_rating_branch)

# ----------------------
# Visualizations
# ----------------------
sns.set(style="whitegrid")

# Bar chart: sales by product line
plt.figure(figsize=(8,5))
sales_by_product.plot(kind="bar", color="skyblue")
plt.title("Total Sales by Product Line")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Pie chart: Payment methods
plt.figure(figsize=(6,6))
data["payment"].value_counts().plot.pie(autopct='%1.1f%%', startangle=90)
plt.title("Payment Methods Distribution")
plt.ylabel("")
plt.show()

# Line chart: sales trend by date
data["date"] = pd.to_datetime(data["date"])
sales_trend = data.groupby("date")["total"].sum()

plt.figure(figsize=(10,5))
sales_trend.plot(kind="line", marker="o")
plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()