import csv
import json
import os
from collections import defaultdict
from datetime import datetime

def analyze_revenue_data(csv_file_path):
    """
    Reads, validates, and analyzes revenue data from a CSV file.
    Generates a text report and a JSON metrics file.
    """
    print(f"Starting analysis for: {csv_file_path}")
    
    # 1. Initialize data structures
    valid_transactions = []
    errors = []
    
    # Metrics
    total_revenue = 0.0
    valid_tx_count = 0
    revenue_by_month = defaultdict(float)
    revenue_by_product = defaultdict(float)
    
    # 2. Read and validate data
    if not os.path.exists(csv_file_path):
        error_msg = f"Error: The file '{csv_file_path}' was not found. Please make sure the file exists in the correct directory."
        print("\n" + "=" * 50)
        print("REVENUE DATA ANALYSIS REPORT".center(50))
        print("=" * 50)
        print(error_msg)
        print("=" * 50)
        return False

    with open(csv_file_path, mode='r', encoding='utf-8') as file:
        reader = csv.reader(file)
        
        try:
            # Read header
            header = next(reader)
        except StopIteration:
            print(f"Error: '{csv_file_path}' is empty.")
            return False

        # Find column indices based on standard names or assume fixed positions based on user request
        header_lower = [col.strip().lower() for col in header]
        
        # Expected columns from requirement
        col_indices = {
            'transaction_id': 0, 'date': 1, 'customer_name': 2, 
            'product': 3, 'amount': 4, 'payment_status': 5
        }
        
        # Override indices if header names match
        for col_name in col_indices:
            if col_name in header_lower:
                col_indices[col_name] = header_lower.index(col_name)

        # Process each row
        for row_number, row in enumerate(reader, start=2): # Start at 2 since row 1 is the header
            # Skip completely empty rows
            if not row or all(not str(item).strip() for item in row):
                continue
                
            # Basic check to avoid index out of range for extremely malformed rows
            if len(row) <= max(col_indices.values()):
                errors.append(f"Row {row_number}: Missing columns. Expected at least {max(col_indices.values())+1} columns, found {len(row)}.")
                continue

            # Extract fields safely using indices
            tx_id = str(row[col_indices['transaction_id']]).strip()
            date_str = str(row[col_indices['date']]).strip()
            product = str(row[col_indices['product']]).strip()
            amount_str = str(row[col_indices['amount']]).strip()

            row_errors = []

            # 2a. Validate transaction_id exists
            if not tx_id:
                row_errors.append("Transaction ID is missing.")

            # 2b. Validate date is YYYY-MM-DD
            valid_date = None
            try:
                valid_date = datetime.strptime(date_str, "%Y-%m-%d")
            except ValueError:
                row_errors.append(f"Invalid date format '{date_str}'. Expected YYYY-MM-DD.")

            # 2c. Validate amount is a valid number
            valid_amount = 0.0
            try:
                # Remove common currency symbols and commas if present
                clean_amount = amount_str.replace('$', '').replace(',', '')
                valid_amount = float(clean_amount)
            except ValueError:
                row_errors.append(f"Invalid amount '{amount_str}'. Must be a number.")

            # Record errors or process valid row
            if row_errors:
                # 2d. Report errors found with row number and description
                errors.append(f"Row {row_number}: " + " | ".join(row_errors))
            else:
                # 3. For valid transactions only, calculate metrics
                valid_transactions.append(row)
                valid_tx_count += 1
                total_revenue += valid_amount
                
                # Revenue broken down by month (YYYY-MM)
                month_key = valid_date.strftime("%Y-%m")
                revenue_by_month[month_key] += valid_amount
                
                # Revenue broken down by product
                prod_key = product if product else "Unknown Product"
                revenue_by_product[prod_key] += valid_amount

    # 3. Calculate Average Transaction Value
    avg_tx_value = total_revenue / valid_tx_count if valid_tx_count > 0 else 0.0

    # 4. Generate a professional report
    report_lines = []
    
    # Title
    report_lines.append("=" * 60)
    report_lines.append("REVENUE DATA ANALYSIS REPORT".center(60))
    report_lines.append("=" * 60)
    report_lines.append("")
    
    # Data Quality Summary
    report_lines.append("--- DATA QUALITY SUMMARY ".ljust(60, "-"))
    report_lines.append(f"Total Rows Processed: {valid_tx_count + len(errors):,}")
    report_lines.append(f"Valid Transactions:   {valid_tx_count:,}")
    report_lines.append(f"Errors Found:         {len(errors):,}")
    report_lines.append("")
    
    # Revenue Metrics
    report_lines.append("--- KEY REVENUE METRICS ".ljust(60, "-"))
    report_lines.append(f"Total Revenue:        ${total_revenue:,.2f}")
    report_lines.append(f"Total Transactions:   {valid_tx_count:,}")
    report_lines.append(f"Average Value:        ${avg_tx_value:,.2f}")
    report_lines.append("")
    
    # Monthly Breakdown
    report_lines.append("--- REVENUE BY MONTH ".ljust(60, "-"))
    if revenue_by_month:
        for month in sorted(revenue_by_month.keys()):
            report_lines.append(f"{month}: ${revenue_by_month[month]:,.2f}")
    else:
        report_lines.append("No data available.")
    report_lines.append("")
    
    # Product Breakdown
    report_lines.append("--- REVENUE BY PRODUCT ".ljust(60, "-"))
    if revenue_by_product:
        # Sort products alphabetically
        for prod in sorted(revenue_by_product.keys()):
            report_lines.append(f"{prod.ljust(25)}: ${revenue_by_product[prod]:,.2f}")
    else:
        report_lines.append("No data available.")
    report_lines.append("")
    
    # Errors Detail List
    if errors:
        report_lines.append("--- ERROR DETAILS ".ljust(60, "-"))
        for err in errors:
            report_lines.append(err)
        report_lines.append("")
        
    report_lines.append("=" * 60)
    report_lines.append("END OF REPORT".center(60))
    report_lines.append("=" * 60)
    
    report_text = "\n".join(report_lines)
    
    # 7. Print the report to the console
    print("\n" + report_text)
    
    # 5. Save the report to a file called "revenue_report.txt"
    report_path = "revenue_report.txt"
    try:
        with open(report_path, "w", encoding='utf-8') as f:
            f.write(report_text)
        print(f"\n[Success] Report saved successfully to: '{report_path}'")
    except Exception as e:
        print(f"\n[Error] Failed to save text report to '{report_path}': {e}")
        
    # 6. Save the metrics as JSON to a file called "revenue_metrics.json"
    json_path = "revenue_metrics.json"
    metrics_data = {
        "status": "success",
        "generated_at": datetime.now().isoformat(),
        "data_quality": {
            "valid_rows": valid_tx_count,
            "error_rows": len(errors)
        },
        "metrics": {
            "total_revenue": round(total_revenue, 2),
            "total_transactions": valid_tx_count,
            "average_transaction_value": round(avg_tx_value, 2)
        },
        "breakdowns": {
            "monthly_revenue": {k: round(v, 2) for k, v in revenue_by_month.items()},
            "product_revenue": {k: round(v, 2) for k, v in revenue_by_product.items()}
        }
    }
    
    try:
        with open(json_path, "w", encoding='utf-8') as json_file:
            json.dump(metrics_data, json_file, indent=4)
        print(f"[Success] JSON Metrics saved successfully to: '{json_path}'\n")
    except Exception as e:
        print(f"[Error] Failed to save JSON metrics to '{json_path}': {e}\n")

    return True

if __name__ == "__main__":
    # Define the input CSV file from requirements
    input_csv_file = "sample_data.csv"
    
    # Run the processing pipeline
    analyze_revenue_data(input_csv_file)
