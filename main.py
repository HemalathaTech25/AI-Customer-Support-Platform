import json
import csv

print("=== Smart E-Commerce AI Support Bot (v2.0) ===")
name = input("Enter your name: ").strip()
print(f"Hello {name}! Ask me about policies, live stock, or your orders.")

faqs = {
    "shipping": "Standard shipping takes 3-5 business days.",
    "return": "You can return any item within 14 days of delivery.",
    "hours": "Our support team is online 24/7!"
}

def check_stock(product_name):
    try:
        with open("inventory.json", mode="r", encoding="utf-8") as file:
            inventory = json.load(file)
        if product_name in inventory:
            qty = inventory[product_name]
            if qty == 0:
                return f"Sorry, {product_name} is currently OUT OF STOCK."
            elif qty < 3:
                return f"Hurry! Only {qty} units of {product_name} left in stock!"
            return f"Yes! {product_name} is in stock ({qty} units available)."
        return f"We don't carry '{product_name}'. Available items: {', '.join(inventory.keys())}."
    except FileNotFoundError:
        return "Inventory system is currently offline."

def check_orders(customer_name):
    try:
        found_orders = []
        with open("orders.csv", mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["Customer"].lower() == customer_name.lower():
                    order_info = f"- {row['Date']} | {row['Product']} x{row['Qty']} | Total: ₹{row['Total with GST (INR)']}"
                    found_orders.append(order_info)
        if found_orders:
            return "\n".join(found_orders)
        return f"No past orders found for {customer_name}."
    except FileNotFoundError:
        return "No orders database found yet."

while True:
    user_msg = input("\nAsk a question (shipping/return/hours), type 'stock', 'orders', or 'exit': ").lower().strip()
    
    if user_msg == "exit":
        print(f"Goodbye {name}! Thanks for shopping with us.")
        break
    elif user_msg == "stock":
        item = input("Which product do you want to check? ").strip().title()
        print("Bot:", check_stock(item))
    elif user_msg == "orders":
        print("Bot: Here are your past orders:\n" + check_orders(name))
    elif user_msg in faqs:
        print("Bot:", faqs[user_msg])
    else:
        print("Bot: Sorry, I don't know that yet. Try 'shipping', 'return', 'hours', 'stock', or 'orders'.")
