import json
import csv
import os
from datetime import datetime

prices = {"Shoes": 1500.0, "Bag": 800.0, "Watch": 2500.0}

def load_inventory():
    with open("inventory.json", mode="r", encoding="utf-8") as file:
        return json.load(file)

def save_inventory(data):
    with open("inventory.json", mode="w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

def save_order_csv(customer, item, qty, total_bill):
    file_exists = os.path.isfile("orders.csv")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open("orders.csv", mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Date", "Customer", "Product", "Qty", "Total with GST (INR)"])
        writer.writerow([timestamp, customer, item, qty, f"{total_bill:.2f}"])

print("=== E-Commerce Store Checkout System ===")
inventory = load_inventory()
customer = input("Enter customer name: ").strip().title()

print("\nAvailable Products:")
for item, price in prices.items():
    stock = inventory.get(item, 0)
    print(f"- {item:<8} | Price: ₹{price:.2f} | In Stock: {stock}")

product = input("\nWhich product does the customer want to buy? ").strip().title()

if product in prices and inventory.get(product, 0) > 0:
    qty = int(input(f"How many units of {product}? "))
    if 0 < qty <= inventory[product]:
        subtotal = prices[product] * qty
        gst = subtotal * 0.18
        total = subtotal + gst

        # Deduct stock & save both JSON and CSV
        inventory[product] -= qty
        save_inventory(inventory)
        save_order_csv(customer, product, qty, total)

        print(f"\n--- Official Receipt for {customer} ---")
        print(f"Item:     {product} x {qty}")
        print(f"Subtotal: ₹{subtotal:.2f}")
        print(f"GST (18%): ₹{gst:.2f}")
        print(f"Total:    ₹{total:.2f}")
        print("Stock updated in inventory.json & order saved to orders.csv!")
    else:
        print(f"Sorry, only {inventory[product]} units available.")
else:
    print("Product unavailable or out of stock.")
