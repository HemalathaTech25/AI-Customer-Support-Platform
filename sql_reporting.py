import sqlite3
import pandas as pd

# 1. Connect to an in-memory SQLite database (no extra files needed)
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# 2. Create two relational tables: Customers and Orders
cursor.execute("""
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT
)
""")

cursor.execute("""
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product TEXT,
    amount REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
""")

# 3. Insert sample records
cursor.executemany("INSERT INTO customers VALUES (?, ?, ?)", [
    (1, "Ramesh Kumar", "Tiruvannamalai"),
    (2, "Priya S.", "Chennai"),
    (3, "Anitha Devi", "Tiruvannamalai"),
    (4, "Karthik R.", "Madurai")
])

cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", [
    (101, 1, "Laptop Stand", 1500.0),
    (102, 1, "USB-C Hub", 1800.0),
    (103, 2, "Wireless Mouse", 650.0),
    (104, 3, "Webcam", 2200.0),
    (105, 4, "Keyboard", 1200.0),
    (106, 3, "Laptop Stand", 1500.0)
])
conn.commit()

# 4. SQL Query 1: JOIN Customers + Orders & filter with WHERE
query_join = """
SELECT c.name AS Customer, c.city AS City, o.product AS Product, o.amount AS Amount
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
WHERE o.amount >= 1000
ORDER BY o.amount DESC
"""

# 5. SQL Query 2: GROUP BY City to calculate total orders and revenue
query_summary = """
SELECT c.city AS City, COUNT(o.order_id) AS Total_Orders, SUM(o.amount) AS Total_Revenue
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.city
ORDER BY Total_Revenue DESC
"""

print("=== SQL QUERY 1: HIGH-VALUE ORDERS (JOIN + WHERE) ===")
print(pd.read_sql_query(query_join, conn).to_string(index=False))

print("\n=== SQL QUERY 2: CITY REVENUE SUMMARY (GROUP BY) ===")
print(pd.read_sql_query(query_summary, conn).to_string(index=False))

conn.close()
