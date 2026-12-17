import csv

print("=== Store Profit Report Analyzer ===")

total_profit = 0.0
product_count = 0
losing_products = []

try:
    with open("profit_report.csv", mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            name = row["Product"]
            profit = float(row["Net Profit"])
            
            total_profit += profit
            product_count += 1
            
            if profit < 0:
                losing_products.append(name)

    print(f"Total Products Analyzed: {product_count}")
    print(f"Combined Net Profit:     ₹{total_profit:.2f}")

    if losing_products:
        print("Alert - Losing Money On:", ", ".join(losing_products))
    else:
        print("Great news! All products are profitable.")

except FileNotFoundError:
    print("Error: profit_report.csv not found. Run profit_calculator.py first!")
