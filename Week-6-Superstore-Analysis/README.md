Superstore Sales & Profit Analysis

Project Overview

This project analyzes the Sample Superstore dataset to understand sales performance, profitability, customer orders, product categories, and regional trends.

Objectives

- Analyze sales and profit performance.
- Compare product categories and regions.
- Explore monthly sales trends.
- Investigate the relationship between discounts and profit.
- Generate data-driven business insights.

Tools & Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Excel
- Power BI (dashboard development planned)

Dataset

The Orders sheet contains 9,994 records and 21 columns. The dataset also includes Returns and People sheets.

Data Validation

- Missing values in Orders: 0
- Duplicate rows in Orders: 0
- Date columns converted to datetime format.
- Processed data exported to CSV.

Key Findings

- Total Sales: 2,297,200.86
- Total Profit: 286,397.02
- Unique Orders: 5,009
- Unique Customers: 793
- Average Discount: 15.62%
- Highest sales category: Technology
- Highest sales region: West
- Furniture has comparatively low profit despite substantial sales.

Visualizations

Five charts were generated:

1. Sales by Category
2. Profit by Category
3. Sales by Region
4. Monthly Sales Trend
5. Discount vs Profit

Charts are stored in the "visualizations" folder.

Project Structure

InternNova_Week6_Superstore/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   ├── sales_analysis.py
│   └── eda_analysis.py
├── visualizations/
├── powerbi/
├── report/
├── presentation/
└── README.md

Business Recommendations

- Investigate low-profit furniture products and their discount levels.
- Review discount strategies to understand their impact on profitability.
- Study regional sales differences to identify growth opportunities.

Project Status

Python data validation and exploratory data analysis are complete. Power BI dashboard and final documentation are planned next.