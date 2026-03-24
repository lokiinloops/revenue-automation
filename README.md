# Revenue Data Automation & Validation

## Project Description

This is a Python script that automates revenue data validation and analysis. It takes messy sales data from a CSV file, cleans it, detects errors, and generates professional reports.

## Problem It Solves

Finance teams spend 2-3 hours manually:
- Checking if dates are correct
- Verifying amounts are valid numbers
- Removing duplicates
- Calculating revenue totals
- Creating summary reports

This script does all of that in 30 seconds with zero errors.

## How It Works

### Input
- `sample_data.csv` - A CSV file with revenue transaction data

### Process
1. **Load & Validate** - Reads CSV and checks for errors
   - Checks transaction IDs exist
   - Validates dates (YYYY-MM-DD format)
   - Ensures amounts are valid numbers
   - Reports all errors with row numbers

2. **Analyze** - Calculates revenue metrics
   - Total revenue
   - Number of transactions
   - Average transaction value
   - Revenue by month
   - Revenue by product

3. **Generate Report** - Creates professional output
   - Data quality summary
   - List of errors found
   - Revenue metrics with formatting
   - Monthly breakdown
   - Product breakdown

### Output
- `revenue_report.txt` - Professional text report
- `revenue_metrics.json` - Metrics in JSON format
- Console output - Printed to screen

## CSV File Format

Required columns:
```
transaction_id,date,customer_name,product,amount,payment_status
TXN001,2024-01-05,Acme Corp,Premium Plan,5000,completed
```

## How to Use

1. Prepare your CSV file with the format above
2. Name it `sample_data.csv`
3. Place it in the same folder as the script
4. Run:
```bash
python revenue_automation.py
```

5. Check the generated files:
   - `revenue_report.txt` - Read the report
   - `revenue_metrics.json` - Use metrics in other programs

## Example Output
```
REVENUE DATA ANALYSIS REPORT

DATA QUALITY SUMMARY
Total rows processed: 12
Valid transactions: 11
Errors found: 1

REVENUE METRICS
Total Revenue: $47,000.00
Total Transactions: 11
Average Transaction Value: $4,272.73

MONTHLY BREAKDOWN
2024-01: $16,500.00
2024-02: $16,500.00
2024-03: $14,000.00

REVENUE BY PRODUCT
Enterprise Plan: $20,000.00
Premium Plan: $15,000.00
```

## Why This Project is Great for Your Portfolio

✅ Solves a real business problem (revenue data automation)
✅ Shows you can write clean, well-organized Python code
✅ Demonstrates data validation and error handling
✅ Produces professional output (reports + JSON)
✅ Uses proper software development practices

## Technologies Used
- Python 3.x
- CSV processing
- JSON export
- Data analysis

## Next Steps
- Add more complex validation rules
- Add data visualization
- Integrate with database
- Add email notification feature
- Deploy to cloud

## Author
Muhammad Bilal Anwar

## Date Created
March 2026
