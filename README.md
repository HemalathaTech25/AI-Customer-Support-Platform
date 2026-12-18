# 🛒 AI E-Commerce Analytics & Customer Support Platform

A full-stack Python, SQLite, Pandas, and Generative AI e-commerce management & customer support web platform built by **Hemalatha R**.

## 🚀 Live Features Built
- **Interactive Web Dashboard (`app.py`):** Streamlit web application combining live store revenue metrics, product catalog tables, sales bar charts, and an interactive Gemini AI Support Assistant.
- **Generative AI + SQL Support Bot (`main.py` v4.0):** Natural-language AI support agent powered by `gemini-3.5-flash-lite` and live SQLite context injection for product stock, budget recommendations, bilingual support, and order tracking.
- **SQLite Database & Checkout Engine (`database_setup.py`, `sql_checkout.py`):** Relational database (`products` & `orders` tables) with automated stock deduction and 18% GST invoice generation.
- **Sales Analytics & Visualization (`sales_analytics.py`, `sales_chart.png`):** Pandas DataFrame revenue aggregation and Matplotlib visual bar charts.
- **Global Currency Pricer (`global_pricer.py`):** Real-time REST API currency converter (`INR` to `USD`, `EUR`, `GBP`) connected to live store inventory.
- **Store Profit, Inventory & Data Cleaning Tools (`profit_calculator.py`, `report_analyzer.py`, `order_cleaner.py`, `inventory_manager.py`, `order_checkout.py`):** Automated net profit/margin calculators, loss-flagging CSV analyzers, and customer phone/name data cleaners.

## 🛠️ Tech Stack
- **Language:** Python 3.15
- **Web UI & Visualization:** Streamlit, Pandas, Matplotlib
- **AI & APIs:** Google GenAI SDK (`gemini-3.5-flash-lite`), REST APIs (`requests`)
- **Database & Storage:** SQLite (`sqlite3`), JSON, CSV
