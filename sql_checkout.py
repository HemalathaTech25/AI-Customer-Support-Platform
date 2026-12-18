import sqlite3
from datetime import datetime

print("=== SQL-Powered E-Commerce Checkout ===")
conn = sqlite3.connect("store.db")
cursor = conn.cursor()

customer = input("Enter customer name: ").strip().title()

print("\n--- Store Catalog (Live from store.db) ---")
cursor.execute("SELECT name, price, stock FROM products")
for name, price, stock in cursor.fetchall():
    print(f"- {name:<12} | Price: ₹{price:.2f} | In Stock: {stock}")

product = input("\nWhich product does the customer want to buy? ").strip()
cursor.execute("SELECT id, name, price, stock FROM products WHERE LOWER(name) = LOWER(?)", (product,))
item = cursor.fetchone()

if item:
    prod_id, prod_name, price, stock = item
    if stock > 0:
        qty = int(input(f"How many units of {prod_name}? "))
        if 0 < qty <= stock:
            subtotal = price * qty
            gst = subtotal * 0.18
            total = subtotal + gst
            order_date = datetime.now().strftime("%Y-%m-%d %H:%M")

            # 1. Deduct stock in SQLite database
            cursor.execute("UPDATE products SET stock = stock - ? WHERE id = ?", (qty, prod_id))

            # 2. Insert new order into SQLite database
            cursor.execute("""
                INSERT INTO orders (order_date, customer_name, product_name, quantity, total_bill)
                VALUES (?, ?, ?, ?, ?)
            """, (order_date, customer, prod_name, qty, total))

            conn.commit()

            print(f"\n--- Official SQL Receipt for {customer} ---")
            print(f"Item:      {prod_name} x {qty}")
            print(f"Subtotal:  ₹{subtotal:.2f}")
            print(f"GST (18%): ₹{gst:.2f}")
            print(f"Total:     ₹{total:.2f}")
            print("Saved to SQLite database 'store.db'!")
        else:
            print(f"Sorry, only {stock} units available.")
    else:
        print(f"Sorry, {prod_name} is out of stock.")
else:
    print("Product not found in store.db.")

conn.close()
