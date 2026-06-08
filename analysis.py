import pandas as pd
import matplotlib.pyplot as plt
import os

# Create charts folder if it doesn't exist
os.makedirs("charts", exist_ok=True)

# Load dataset
df = pd.read_csv("dataset.csv", encoding="latin1")

# Remove duplicates
df.drop_duplicates(inplace=True)

# Remove rows with missing descriptions
df = df.dropna(subset=["Description"])

# Convert date column
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Create Sales column
df["Sales"] = df["Quantity"] * df["UnitPrice"]

# -----------------------------
# Monthly Revenue Trend
# -----------------------------
monthly_sales = df.groupby(
    df["InvoiceDate"].dt.to_period("M")
)["Sales"].sum()

monthly_sales.plot(figsize=(10,5))
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/sales_trend.png")
plt.close()

# -----------------------------
# Top Selling Products
# -----------------------------
top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

top_products.plot(kind="bar", figsize=(10,5))
plt.title("Top 10 Selling Products")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("charts/top_products.png")
plt.close()

# -----------------------------
# High Value Countries
# -----------------------------
country_sales = (
    df.groupby("Country")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

country_sales.plot(kind="bar", figsize=(10,5))
plt.title("Top Revenue Generating Countries")
plt.xlabel("Country")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/category_sales.png")
plt.close()

# -----------------------------
# Regional Performance
# -----------------------------
country_sales.plot(kind="pie", autopct="%1.1f%%", figsize=(8,8))
plt.ylabel("")
plt.title("Regional Sales Distribution")
plt.tight_layout()
plt.savefig("charts/regional_sales.png")
plt.close()

# -----------------------------
# Key Insights
# -----------------------------
print("\n========== KEY INSIGHTS ==========")
print(f"Total Transactions : {len(df)}")
print(f"Total Revenue      : {df['Sales'].sum():.2f}")

print("\nTop 5 Products:")
print(top_products.head())

print("\nTop 5 Countries by Revenue:")
print(country_sales.head())

print("\nAnalysis completed successfully!")
print("Charts have been saved inside the 'charts' folder.")