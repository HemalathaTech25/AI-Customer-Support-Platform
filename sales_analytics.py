import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("store.db")
cursor = conn.cursor()

# Add sample orders if only 1 order exists so our chart compares multiple products
cursor.execute("SELECT COUNT(*) FROM orders")
if cursor.fetchone()[0] <= 1:
    sample_orders = [
        ("2026-12-18 10:15", "Arun Kumar", "Shoes", 2, 3540.00),
        ("2026-12-18 11:05", "Priya S", "Watch", 1, 2950.00),
        ("2026-12-18 11:20", "Karthik M", "Bag", 3, 2832.00)
    ]
    cursor.executemany("""
        INSERT INTO orders (order_date, customer_name, product_name, quantity, total_bill)
        VALUES (?, ?, ?, ?, ?)
    """, sample_orders)
    conn.commit()

# Load SQL orders directly into a Pandas DataFrame
df = pd.read_sql_query("SELECT * FROM orders", conn)
conn.close()

print("=== Store Sales Analytics Report (Pandas) ===")
print(df[["order_date", "customer_name", "product_name", "quantity", "total_bill"]])

# Group revenue by product
revenue_by_product = df.groupby("product_name")["total_bill"].sum()
print("\n--- Total Revenue by Product (INR) ---")
print(revenue_by_product)
print(f"\nGrand Total Store Revenue: ₹{df['total_bill'].sum():.2f}")

# Generate and save a professional bar chart
plt.figure(figsize=(8, 5))
revenue_by_product.plot(kind="bar", color=["#2563eb", "#16a34a", "#f59e0b", "#dc2626"])
plt.title("E-Commerce Store Revenue by Product", fontsize=14, fontweight="bold")
plt.xlabel("Product Name")
plt.ylabel("Total Revenue (₹ INR)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("sales_chart.png")

print("\nChart saved as 'sales_chart.png'! Click it in your sidebar to view.")
