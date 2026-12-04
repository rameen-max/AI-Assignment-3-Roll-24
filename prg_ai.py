import pandas as pd
import os

files = [f for f in os.listdir() if f.endswith((".xlsx", ".xls"))]

print("Excel files found:", files)

if len(files) == 1:
    df = pd.read_excel(files[0])

    print("\nDataset loaded successfully!")
    print("Dataset shape:", df.shape)

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nColumn names:")
    print(df.columns.tolist())

else:
    print("Please check that only one Excel dataset is in this folder.")

# step 2: data inspection

print("\n========== DATA INSPECTION ==========")

# check dataset information
print("\nDataset information:")
print(df.info())

# check data types
print("\nData types:")
print(df.dtypes)

# check missing values
print("\nMissing values:")
print(df.isnull().sum())

# check duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())

# summary statistics
print("\nSummary statistics:")
print(df.describe())

# clean duplicate records
df = df.drop_duplicates()

# save cleaned dataset
df.to_csv("cleaned_superstore.csv", index=False)

print("\nCleaned dataset saved successfully!")
print("Final dataset shape:", df.shape)


# step 3: sales analysis and visualization

import matplotlib.pyplot as plt
import seaborn as sns

# graph 1: sales by region
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Region", y="Sales", estimator=sum)
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("sales_by_region.png")
plt.show()

# graph 2: sales by category
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Category", y="Sales", estimator=sum)
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.show()

print("Sales graphs created successfully!")

# step 4: profit analysis

# graph 3: profit by region
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Region", y="Profit", estimator=sum)
plt.title("Total Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.tight_layout()
plt.savefig("profit_by_region.png")
plt.show()

# graph 4: profit by category
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Category", y="Profit", estimator=sum)
plt.title("Total Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.tight_layout()
plt.savefig("profit_by_category.png")
plt.show()

print("Profit graphs created successfully!")

# graph 5: discount and profit relationship

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Discount", y="Profit")
plt.title("Relationship Between Discount and Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("discount_vs_profit.png")
plt.show()

print("Discount analysis graph created successfully!")

# step 5: monthly sales and profit analysis

df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_data = df.groupby("Month")[["Sales", "Profit"]].sum()

print("\nMonthly Sales and Profit:")
print(monthly_data)

# graph 6: monthly sales
plt.figure(figsize=(12, 5))
plt.plot(monthly_data.index, monthly_data["Sales"], marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()

# graph 7: monthly profit
plt.figure(figsize=(12, 5))
plt.plot(monthly_data.index, monthly_data["Profit"], marker="o")
plt.title("Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Total Profit")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("monthly_profit.png")
plt.show()

print("Monthly analysis completed successfully!")

# step 6: product and customer analysis

# sales by customer segment
segment_sales = df.groupby("Segment")["Sales"].sum()

print("\nSales by Customer Segment:")
print(segment_sales)

# profit by customer segment
segment_profit = df.groupby("Segment")["Profit"].sum()

print("\nProfit by Customer Segment:")
print(segment_profit)

# top 10 products by sales
top_products = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)

print("\nTop 10 Products by Sales:")
print(top_products)

# graph 8: customer segment sales
plt.figure(figsize=(8, 5))
segment_sales.plot(kind="bar")
plt.title("Sales by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("segment_sales.png")
plt.show()

# graph 9: top 10 products
plt.figure(figsize=(10, 6))
top_products.sort_values().plot(kind="barh")
plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product Name")
plt.tight_layout()
plt.savefig("top_10_products.png")
plt.show()

print("Product and customer analysis completed!")

# step 7: business insights

print("\n========== BUSINESS INSIGHTS ==========")

# region with highest sales
region_sales = df.groupby("Region")["Sales"].sum()
print("\nHighest Sales Region:")
print(region_sales.idxmax(), region_sales.max())

# category with highest profit
category_profit = df.groupby("Category")["Profit"].sum()
print("\nMost Profitable Category:")
print(category_profit.idxmax(), category_profit.max())

# category with lowest profit
print("\nLowest Profit Category:")
print(category_profit.idxmin(), category_profit.min())

# subcategory with lowest profit
subcategory_profit = df.groupby("Sub-Category")["Profit"].sum()
print("\nLowest Profit Sub-Category:")
print(subcategory_profit.idxmin(), subcategory_profit.min())

# discount analysis
df["Discount Group"] = pd.cut(
    df["Discount"],
    bins=[-0.01, 0.1, 0.2, 0.3, 0.5, 1],
    labels=["0-10%", "10-20%", "20-30%", "30-50%", "50-100%"]
)

discount_profit = df.groupby("Discount Group", observed=False)["Profit"].mean()

print("\nAverage Profit by Discount:")
print(discount_profit)

print("\nBusiness insights generated successfully!")

# step 8: unexpected result investigation

print("\n========== UNEXPECTED RESULTS ==========")

# profit and sales by sub-category
sub_analysis = df.groupby("Sub-Category").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Discount": "mean"
})

print("\nSub-category analysis:")
print(sub_analysis.sort_values("Profit"))

# find loss-making sub-categories
print("\nLoss-making sub-categories:")
print(sub_analysis[sub_analysis["Profit"] < 0])

# find high sales but low profit
print("\nHighest sales but lowest profit:")
print(sub_analysis.sort_values("Sales", ascending=False).head(5))

# save analysis
sub_analysis.to_csv("unexpected_results.csv")

print("\nUnexpected results saved successfully!")

# step 9: recommendations and reflection

print("\n========== BUSINESS RECOMMENDATIONS ==========")

# recommendation 1
best_region = region_sales.idxmax()

print("\nRecommendation 1:")
print("Focus on the", best_region, "region because it generates the highest sales.")
print("Study its successful products and customer demand.")

# recommendation 2
worst_subcategory = sub_analysis["Profit"].idxmin()

print("\nRecommendation 2:")
print("Review the", worst_subcategory, "subcategory because it has the lowest profit.")
print("Check its discounts, costs and pricing.")

print("\n========== REFLECTION ==========")

print("I grouped sales and profit by region, category and sub-category.")
print("This helped identify differences in business performance.")
print("The analysis shows associations, not proof of cause.")
print("More information about costs and customer behavior could improve the conclusions.")

print("\nAssignment analysis completed successfully!")

