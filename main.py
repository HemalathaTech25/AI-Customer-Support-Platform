import os
import sqlite3
from google import genai

# Load API key from .env file safely
if os.path.exists(".env"):
    with open(".env", "r", encoding="utf-8") as f:
        for line in f:
            if line.strip().startswith("GEMINI_API_KEY="):
                raw_key = line.strip().split("=", 1)[1].strip().strip('"').strip("'")
                os.environ["GEMINI_API_KEY"] = raw_key

client = genai.Client()

def get_store_context(customer_name):
    conn = sqlite3.connect("store.db")
    cursor = conn.cursor()

    cursor.execute("SELECT name, price, stock FROM products")
    products = cursor.fetchall()
    catalog_text = "\n".join([f"- {n}: ₹{p:.2f} ({s} in stock)" for n, p, s in products])

    cursor.execute(
        "SELECT order_date, product_name, quantity, total_bill FROM orders WHERE LOWER(customer_name) = LOWER(?)",
        (customer_name,)
    )
    orders = cursor.fetchall()
    conn.close()

    if orders:
        orders_text = "\n".join([f"- {d} | {p} x{q} | Total: ₹{t:.2f}" for d, p, q, t in orders])
    else:
        orders_text = "No past orders found for this customer."

    return f"""
You are a friendly, helpful AI Customer Support Assistant for an Indian e-commerce store.
Store Policies:
- Standard shipping takes 3-5 business days (free above ₹999).
- 14-day easy returns on all items.
- Support hours: 24/7.

Live Product Catalog:
{catalog_text}

Customer Name: {customer_name}
Customer Order History:
{orders_text}

Answer the customer's question accurately using ONLY the live store data above. Keep answers concise, warm, and helpful.
"""

print("=== Smart E-Commerce AI Support Bot (v4.0 - Powered by Gemini AI + SQL) ===")
name = input("Enter your name: ").strip()
print(f"Hello {name}! Ask me ANYTHING about products, prices, recommendations, or your orders (type 'exit' to quit).")

while True:
    user_msg = input("\nYou: ").strip()
    if user_msg.lower() == "exit":
        print(f"Goodbye {name}! Thanks for shopping with us.")
        break
    if not user_msg:
        continue

    try:
        system_context = get_store_context(name)
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=f"{system_context}\n\nCustomer Question: {user_msg}"
        )
        print(f"\nAI Bot: {response.text}")
    except Exception as e:
        print("\nAI Error:", e)

