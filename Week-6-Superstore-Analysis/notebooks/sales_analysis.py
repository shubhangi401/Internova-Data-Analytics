import pandas as pd
from pathlib import Path

# Project folders
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "Sample - Superstore (2).xls"
OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load the Orders sheet
df = pd.read_excel(DATA_FILE, sheet_name="Orders")

print("SUPERSTORE SALES ANALYSIS")
print("=" * 40)
print("Dataset shape:", df.shape)
print("Total missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())

print("\nColumn data types:")
print(df.dtypes)

# Convert date columns when present
for column in ["Order Date", "Ship Date"]:
    if column in df.columns:
        df[column] = pd.to_datetime(df[column], errors="coerce")

# Save a cleaned copy without changing the original file
output_file = OUTPUT_DIR / "superstore_orders_cleaned.csv"
df.to_csv(output_file, index=False)

print("\nCleaned dataset saved to:", output_file)