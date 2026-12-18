import sqlite3

# Connect to (or create) the SQLite database file
conn = sqlite3.connect("store.db")
cursor = conn.cursor()

# 1. Create Products Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    price REAL NOT NULL,
    stock INTEGER NOT NULL
)
""")

# 2. Create Orders Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_date TEXT NOT NULL,
    customer_name TEXT NOT NULL,
    product_name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    total_bill REAL NOT NULL
)
""")

# Insert starting store products (ignores if already added)
starting_products = [
    ("Shoes", 1500.0, 10),
    ("Bag", 800.0, 5),
    ("Watch", 2500.0, 8),
    ("Headphones", 1200.0, 15)
]

cursor.executemany("""
INSERT OR IGNORE INTO products (name, price, stock)
VALUES (?, ?, ?)
""", starting_products)

conn.commit()
conn.close()

print("Database 'store.db' created and populated with products successfully!")
