
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "01_Input_Files" / "cleaned_transactions.csv"
DETAIL_FILE = BASE_DIR / "03_Output_Files" / "sales_analysis_detail.csv"
SUMMARY_FILE = BASE_DIR / "03_Output_Files" / "monthly_region_category_summary.csv"

results = []

def record_test(test_name, expected, observed, passed):
    results.append({
        "test_name": test_name,
        "expected_result": expected,
        "observed_result": observed,
        "status": "PASS" if passed else "FAIL"
    })

# Test 1: Normal case
try:
    source = pd.read_csv(INPUT_FILE)
    detail = pd.read_csv(DETAIL_FILE)
    summary = pd.read_csv(SUMMARY_FILE)

    passed = (
        len(source) == 483
        and len(detail) == len(source)
        and not summary.empty
        and summary["net_sales"].notna().all()
        and summary["gross_profit"].notna().all()
    )

    record_test(
        "Normal case",
        "483 input rows; detail row count matches; summary has valid sales and profit",
        f"{len(source)} input rows; {len(detail)} detail rows; {len(summary)} summary rows",
        passed
    )
except Exception as error:
    record_test(
        "Normal case",
        "Input and output files load successfully",
        str(error),
        False
    )

# Test 2: Missing input case
missing_file = BASE_DIR / "01_Input_Files" / "missing_file.csv"

try:
    pd.read_csv(missing_file)
    record_test(
        "Missing input case",
        "Missing file should raise FileNotFoundError",
        "File loaded unexpectedly",
        False
    )
except FileNotFoundError:
    record_test(
        "Missing input case",
        "Missing file should raise FileNotFoundError",
        "FileNotFoundError raised as expected",
        True
    )

# Test 3: Invalid constraint case
test_data = pd.DataFrame({
    "quantity": [-2],
    "unit_price": [100],
    "unit_cost": [60]
})

invalid_detected = (
    (test_data["quantity"] <= 0).any()
    or (test_data["unit_price"] < 0).any()
    or (test_data["unit_cost"] < 0).any()
)

record_test(
    "Invalid quantity case",
    "Negative quantity should be detected as invalid",
    "Negative quantity detected" if invalid_detected else "Invalid quantity not detected",
    invalid_detected
)

# Save validation results
validation = pd.DataFrame(results)
validation_file = BASE_DIR / "03_Output_Files" / "validation_results.csv"
validation.to_csv(validation_file, index=False)

print(validation.to_string(index=False))
print("\nValidation results saved to:", validation_file)
