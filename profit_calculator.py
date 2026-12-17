import csv
import os
print("=== E-Commerce Store Profit Calculator ===")

while True:
    product = input("\nEnter product name (or type 'exit' to quit): ").strip()
    if product.lower() == "exit":
        print("Closing Profit Calculator. Goodbye!")
        break

    selling_price = float(input("Enter selling price (₹): "))
    product_cost = float(input("Enter product cost (₹): "))
    shipping_cost = float(input("Enter shipping cost (₹): "))
    discount_pct = float(input("Enter discount percentage (e.g., 10 for 10%): "))

    final_price = selling_price - (selling_price * (discount_pct / 100))
    platform_fee = final_price * 0.05
    net_profit = final_price - product_cost - shipping_cost - platform_fee
    margin = (net_profit / final_price) * 100

    print(f"\n--- Profit Report for {product} ---")
    print(f"Final Selling Price: ₹{final_price:.2f}")
    print(f"Platform Fee (5%):   ₹{platform_fee:.2f}")
    print(f"Net Profit:          ₹{net_profit:.2f}")
    print(f"Profit Margin:       {margin:.1f}%")

    if net_profit < 0:
        print("Status: WARNING! You are losing money on this product.")
    elif margin < 15:
        print("Status: LOW MARGIN. Consider raising the price.")
    else:
        print("Status: HEALTHY PROFIT! Good to sell.")
    file_exists = os.path.isfile("profit_report.csv")
    with open("profit_report.csv", mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Product", "Final Price", "Platform Fee", "Net Profit", "Margin %"])
        writer.writerow([product, f"{final_price:.2f}", f"{platform_fee:.2f}", f"{net_profit:.2f}", f"{margin:.1f}%"])
    print("Saved to profit_report.csv!")
