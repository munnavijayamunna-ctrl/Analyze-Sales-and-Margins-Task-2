
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "01_Input_Files" / "cleaned_transactions.csv"
OUTPUT_DIR = BASE_DIR / "03_Output_Files"

OUTPUT_DIR.mkdir(exist_ok=True)

# Read input data
df = pd.read_csv(INPUT_FILE)

# Check required columns
required_columns = [
    "order_id", "date", "region", "category",
    "quantity", "unit_price", "unit_cost",
    "returned", "sales_amount"
]

missing_columns = [col for col in required_columns if col not in df.columns]

if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")

# Convert data types
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
df["unit_cost"] = pd.to_numeric(df["unit_cost"], errors="coerce")
df["returned"] = pd.to_numeric(df["returned"], errors="coerce")

# Remove rows with invalid required values
df = df.dropna(subset=[
    "date", "quantity", "unit_price", "unit_cost", "returned"
])

# Create month column
df["month"] = df["date"].dt.to_period("M").astype(str)

# Calculate sales and cost
df["net_sales"] = 0.0
df["cost"] = 0.0

valid_sales = df["returned"] == 0

df.loc[valid_sales, "net_sales"] = (
    df.loc[valid_sales, "quantity"] *
    df.loc[valid_sales, "unit_price"]
)

df.loc[valid_sales, "cost"] = (
    df.loc[valid_sales, "quantity"] *
    df.loc[valid_sales, "unit_cost"]
)

# Calculate gross profit
df["gross_profit"] = df["net_sales"] - df["cost"]

# Group by month, region and category
summary = (
    df.groupby(["month", "region", "category"], as_index=False)
    .agg(
        transaction_count=("order_id", "count"),
        returned_count=("returned", lambda x: (x == 1).sum()),
        net_sales=("net_sales", "sum"),
        total_cost=("cost", "sum"),
        gross_profit=("gross_profit", "sum")
    )
)

# Calculate return rate and margin
summary["return_rate_pct"] = (
    summary["returned_count"] /
    summary["transaction_count"].replace(0, pd.NA) * 100
).fillna(0)

summary["margin_pct"] = (
    summary["gross_profit"] /
    summary["net_sales"].replace(0, pd.NA) * 100
).fillna(0)

# Save detailed and summary outputs
df.to_csv(OUTPUT_DIR / "sales_analysis_detail.csv", index=False)
summary.to_csv(OUTPUT_DIR / "monthly_region_category_summary.csv", index=False)

print("Sales analysis completed successfully!")
print(f"Input rows processed: {len(df)}")
print(f"Summary rows created: {len(summary)}")
print(f"Total net sales: {df['net_sales'].sum():.2f}")
print(f"Total gross profit: {df['gross_profit'].sum():.2f}")
print(f"Total returned transactions: {(df['returned'] == 1).sum()}")
print(f"Output folder: {OUTPUT_DIR}")
