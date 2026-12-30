import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project paths
ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "processed" / "superstore_orders_cleaned.csv"
CHART_DIR = ROOT / "visualizations"
CHART_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned data
df = pd.read_csv(DATA_FILE, parse_dates=["Order Date", "Ship Date"])

sns.set_theme(style="whitegrid")

print("EXPLORATORY DATA ANALYSIS")
print("=" * 40)

# Overall business performance
print("\nTotal Sales:", round(df["Sales"].sum(), 2))
print("Total Profit:", round(df["Profit"].sum(), 2))
print("Total Orders:", df["Order ID"].nunique())
print("Total Customers:", df["Customer ID"].nunique())
print("Average Discount:", round(df["Discount"].mean() * 100, 2), "%")

# Sales and profit by category
category_summary = df.groupby("Category")[["Sales", "Profit"]].sum()
print("\nSales and Profit by Category:")
print(category_summary.round(2))

# Sales by region
region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
print("\nSales by Region:")
print(region_sales.round(2))

# Chart 1: Sales by category
category_summary["Sales"].sort_values().plot(
    kind="bar", title="Total Sales by Category"
)
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(CHART_DIR / "sales_by_category.png", dpi=150)
plt.close()

# Chart 2: Profit by category
category_summary["Profit"].sort_values().plot(
    kind="bar", title="Total Profit by Category"
)
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig(CHART_DIR / "profit_by_category.png", dpi=150)
plt.close()

# Chart 3: Sales by region
region_sales.sort_values().plot(
    kind="bar", title="Total Sales by Region"
)
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(CHART_DIR / "sales_by_region.png", dpi=150)
plt.close()

# Chart 4: Monthly sales trend
monthly_sales = (
    df.set_index("Order Date")["Sales"]
    .resample("MS")
    .sum()
)
monthly_sales.plot(title="Monthly Sales Trend")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(CHART_DIR / "monthly_sales_trend.png", dpi=150)
plt.close()

# Chart 5: Discount vs Profit
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Discount", y="Profit", alpha=0.35)
plt.title("Relationship Between Discount and Profit")
plt.tight_layout()
plt.savefig(CHART_DIR / "discount_vs_profit.png", dpi=150)
plt.close()

print("\nFive charts saved in:", CHART_DIR)