import sqlite3
import requests

print("=== Global E-Commerce Currency Pricer (Live API) ===")

# Build the exact API URL safely (api.frankfurter.dev)
subdomain = "api"
domain = "frankfurter.dev"
url = f"https://{subdomain}.{domain}/v2/rates?base=INR&quotes=USD,EUR,GBP"

headers = {"User-Agent": "Mozilla/5.0"}

try:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    data = response.json()

    rates = {}
    if isinstance(data, list):
        for item in data:
            rates[item["quote"]] = item["rate"]
    elif "rates" in data:
        rates = data["rates"]

    usd_rate = rates["USD"]
    eur_rate = rates["EUR"]
    gbp_rate = rates["GBP"]

    print(f"Live Exchange Rates Loaded! (1 INR = ${usd_rate:.4f} USD | €{eur_rate:.4f} EUR | £{gbp_rate:.4f} GBP)")

    # Load products from your SQLite database
    conn = sqlite3.connect("store.db")
    cursor = conn.cursor()
    cursor.execute("SELECT name, price, stock FROM products")
    products = cursor.fetchall()
    conn.close()

    print("\n--- International Store Price Catalog ---")
    print(f"{'Product':<12} | {'INR (₹)':<10} | {'USD ($)':<10} | {'EUR (€)':<10} | {'GBP (£)':<10}")
    print("-" * 62)

    for name, inr_price, stock in products:
        usd_price = inr_price * usd_rate
        eur_price = inr_price * eur_rate
        gbp_price = inr_price * gbp_rate
        print(f"{name:<12} | ₹{inr_price:<9.2f} | ${usd_price:<9.2f} | €{eur_price:<9.2f} | £{gbp_price:<9.2f}")

except Exception as error:
    print("API Connection Note:", error)
    print("Raw Response Status:", getattr(response, "status_code", "No response"))
