import os
import sqlite3
import pandas as pd
import streamlit as st
from google import genai

# Load API key safely from .env
if os.path.exists(".env"):
    with open(".env", "r", encoding="utf-8") as f:
        for line in f:
            if line.strip().startswith("GEMINI_API_KEY="):
                raw_key = line.strip().split("=", 1)[1].strip().strip('"').strip("'")
                os.environ["GEMINI_API_KEY"] = raw_key

client = genai.Client()

st.set_page_config(page_title="AI E-Commerce Platform", page_icon="🛒", layout="wide")
st.title("🛒 AI E-Commerce Analytics & Customer Support Platform")
st.caption("Built by Hemalatha R | Powered by Python, SQLite, Pandas & Gemini AI")

# Sidebar for Customer Login
customer_name = st.sidebar.text_input("Customer Name", value="Hemalatha R")

# Load live data from SQLite
conn = sqlite3.connect("store.db")
products_df = pd.read_sql_query("SELECT name AS Product, price AS 'Price (INR)', stock AS Stock FROM products", conn)
orders_df = pd.read_sql_query("SELECT order_date AS Date, customer_name AS Customer, product_name AS Product, quantity AS Qty, total_bill AS 'Total (INR)' FROM orders", conn)
conn.close()

# Top Metrics Row
col1, col2, col3 = st.columns(3)
col1.metric("Total Store Revenue", f"₹{orders_df['Total (INR)'].sum():,.2f}")
col2.metric("Total Orders", len(orders_df))
col3.metric("Products in Catalog", len(products_df))

st.divider()

# Two-Column Layout: Left = Data & Chart | Right = Gemini AI Support Chat
left_col, right_col = st.columns([1.1, 1])

with left_col:
    st.subheader("📊 Live Product Catalog & Revenue")
    st.dataframe(products_df, use_container_width=True, hide_index=True)

    st.subheader("📈 Revenue by Product (INR)")
    rev_chart = orders_df.groupby("Product")["Total (INR)"].sum()
    st.bar_chart(rev_chart)

with right_col:
    st.subheader("🤖 Live Gemini AI Support Assistant")
    user_question = st.text_input("Ask about stock, prices, recommendations, or your past orders:")

    if st.button("Ask AI Assistant", type="primary") and user_question:
        catalog_text = products_df.to_string(index=False)
        cust_orders = orders_df[orders_df["Customer"].str.lower() == customer_name.strip().lower()]
        orders_text = cust_orders.to_string(index=False) if not cust_orders.empty else "No past orders found."

        prompt = f"""
You are a helpful AI Customer Support Assistant for an Indian e-commerce store.
Store Policies: 3-5 day shipping (free above ₹999), 14-day easy returns, 24/7 support.
Live Catalog:
{catalog_text}

Customer: {customer_name}
Customer Orders:
{orders_text}

Answer concisely and warmly: {user_question}
"""
        with st.spinner("Checking live SQL database & thinking..."):
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )
            st.success(response.text)
