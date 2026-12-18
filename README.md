# Task 2 – Analyze Sales and Margins

## 1. Project Overview
This project analyzes cleaned transaction records to calculate net sales, total cost, gross profit, profit margin, and return rate.

## 2. Input Data
- Input file: `01_Input_Files/cleaned_transactions.csv`
- Total input records: 483
- Data source: Cleaned output from Task 1.

## 3. Tools Used
- Python 3.14.3
- pandas
- Visual Studio Code
- PowerShell Terminal

## 4. Business Rules and Calculations
- Returned transactions (`returned = 1`) are excluded from net sales and cost.
- Net Sales = Quantity × Unit Price.
- Cost = Quantity × Unit Cost.
- Gross Profit = Net Sales − Cost.
- Profit Margin (%) = Gross Profit / Net Sales × 100.
- Return Rate (%) = Returned Transactions / Total Transactions × 100.
- Results are grouped by month, region, and category.

## 5. Overall Results
- Input rows processed: 483
- Summary rows created: 79
- Total Net Sales: 699,180.00
- Total Gross Profit: 244,662.88
- Returned Transactions: 39

## 6. Key Findings
- Home category recorded the highest net sales: 190,450.00.
- Home category recorded the highest gross profit: 68,606.18.
- West region recorded the highest net sales: 195,320.00.
- South region recorded the lowest net sales: 142,400.00.

## 7. Validation
Three validation tests were completed:
1. Normal case – PASS
2. Missing input case – PASS
3. Invalid quantity case – PASS

Total tests: 3  
Passed: 3  
Failed: 0

## 8. Output Files
- `sales_analysis_detail.csv`
- `monthly_region_category_summary.csv`
- `validation_results.csv`
- `key_findings.txt`

## 9. Evidence
Screenshots are stored in the `04_Evidence` folder:
- `01_analysis_success.png`
- `02_validation_success.png`

## 10. Limitations
- Analysis uses the supplied cleaned transaction dataset.
- Returned transactions are excluded from sales and cost calculations.
- Results depend on the accuracy of the input data.
- This is a practice analysis project using simulated retail transaction data.

## 11. How to Run
Run the following commands from the project folder:

```powershell
python .\02_Working_Files\analyze_sales.py
python .\02_Working_Files\validate_analysis.py
```