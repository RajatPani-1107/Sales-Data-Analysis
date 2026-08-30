import pandas as pd
import matplotlib

import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

df = pd.read_csv("sales_data.csv")

print(df.head())
print(df.shape)
print(df.info())

# Check missing values
print(df.isnull().sum())

# Remove duplicates
df.drop_duplicates(inplace=True)

# Convert date column
df['Sale_Date'] = pd.to_datetime(df['Sale_Date'])
print("Cleaned Shape:", df.shape)

print(df.describe())

total_sales = df['Sales_Amount'].sum()
print("Total Revenue =", total_sales)

df['Month'] = df['Sale_Date'].dt.month_name()

monthly_sales = df.groupby('Month')['Sales_Amount'].sum()

order = ['January','February','March','April','May','June',
         'July','August','September','October','November','December']

monthly_sales = monthly_sales.reindex(order)
plt.figure(figsize=(12,6))
monthly_sales.plot(marker='o')

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales Amount")
plt.xticks(rotation=45)

plt.savefig("monthly_sales_trend.png", dpi=300, bbox_inches='tight')
plt.show()

category_sales = df.groupby('Product_Category')['Sales_Amount'].sum()
plt.figure(figsize=(8,5))
sns.barplot(
    x=category_sales.index,
    y=category_sales.values
)
plt.title("Sales by Product Category")
plt.savefig("product_category_sales.png", dpi=300, bbox_inches='tight')
plt.show()

region_sales = df.groupby('Region')['Sales_Amount'].sum()
plt.figure(figsize=(8,5))
sns.barplot(
    x=region_sales.index,
    y=region_sales.values
)
plt.title("Region Wise Sales")
plt.savefig("region_sales.png", dpi=300, bbox_inches='tight')
plt.show()

channel_sales = df.groupby('Sales_Channel')['Sales_Amount'].sum().sort_values(ascending=False)
plt.figure(figsize=(6,5))
plt.pie(
    channel_sales,
    labels=channel_sales.index,
    autopct='%1.1f%%',
    startangle=90
)
plt.title("Sales Channel Distribution")
plt.axis('equal')
plt.savefig("channel_sales.png",dpi=300)
plt.show()

customer_sales = df.groupby('Customer_Type')['Sales_Amount'].sum()

plt.figure(figsize=(6,5))
sns.barplot(
    x=customer_sales.index,
    y=customer_sales.values
)

plt.title("Sales by Customer Type")
plt.xlabel("customer_Type")
plt.ylabel("sales_Amount")
plt.savefig("customer_sales.png",dpi=300)
plt.show()

rep_sales = df.groupby('Sales_Rep')['Sales_Amount'].sum().sort_values(ascending=False)

plt.figure(figsize=(8,5))
sns.barplot(
    x=rep_sales.index,
    y=rep_sales.values
)

plt.title("Sales Performance of Representatives")
plt.xlabel("sales_rep")
plt.ylabel("sales_Amount")
plt.savefig("rep_sales.png",dpi=300)
plt.show()

plt.figure(figsize=(8,6))
sns.scatterplot(
    data=df,
    x='Discount',
    y='Sales_Amount'
)

plt.title("Discount vs Sales Amount")
plt.savefig("Discount_sales.png",dpi=300)
plt.show()

numeric_cols = [
    'Sales_Amount',
    'Quantity_Sold',
    'Unit_Cost',
    'Unit_Price',
    'Discount'
]
plt.figure(figsize=(8,6))

sns.heatmap(
    df[numeric_cols].corr(),
    annot=True,
    cmap='coolwarm'
)

plt.title("Correlation Matrix")
plt.savefig("correlation matrix.png",dpi=300)
plt.show()


top_products = (
    df.groupby('Product_ID')['Sales_Amount']
      .sum()
      .sort_values(ascending=False)
      .head(10)
      .reset_index()
)

plt.figure(figsize=(10,6))

ax = sns.barplot(
    data=top_products,
    x='Sales_Amount',
    y='Product_ID'
)

for p in ax.patches:
    ax.annotate(
        f"₹{p.get_width():,.0f}",
        (p.get_width(), p.get_y() + p.get_height()/2),
        va='center'
    )

plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue (₹)")
plt.ylabel("Product ID")

plt.tight_layout()
plt.savefig("top_10_products_revenue.png", dpi=300)
plt.show()


print("\n======== SALES ANALYSIS SUMMARY =========")

print("Total Revenue:", df['Sales_Amount'].sum())
print("Best Category:", category_sales.idxmax())
print("Best Region:", region_sales.idxmax())
print("Best Sales Channel:", channel_sales.idxmax())
print("Top Product:", top_products.index[0])
print("Top Sales Representative:", rep_sales.index[0])

print("============================================")