import pandas as pd
import re

# 1. Realistic messy client data (bad phones, invalid emails, mixed dates, messy names)
raw_data = {
    "Customer_Name": ["  ramesh KUMAR ", "priya s.", "  ANITHA devi", "karthik 123", "divya m"],
    "Phone": ["9876543210", "+91 98765-43211", "12345", "98765 43212", None],
    "Email": ["ramesh@gmail.com", "priya-at-yahoo.com", "anitha@outlook.com", "karthik@gmail.com", "invalid_email"],
    "Join_Date": ["19/12/2026", "2026-12-18", "15-12-2026", "Dec 14, 2026", "not_a_date"],
    "Order_Amount": ["₹1,500", "$20", "850", "-50", "2400"]
}

df = pd.DataFrame(raw_data)

# --- SKILL 1: NORMALIZATION (Standardizing inconsistent formats) ---
# Clean names to Title Case and strip extra spaces/numbers
df["Clean_Name"] = df["Customer_Name"].str.replace(r"[^a-zA-Z\s.]", "", regex=True).str.strip().str.title()

# Normalize phone numbers to 10-digit Indian format
def normalize_phone(val):
    if pd.isna(val):
        return "MISSING"
    digits = re.sub(r"\D", "", str(val))
    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]
    return digits if len(digits) == 10 else "INVALID_PHONE"

df["Clean_Phone"] = df["Phone"].apply(normalize_phone)

# Normalize mixed date formats into standard YYYY-MM-DD
df["Clean_Date"] = pd.to_datetime(df["Join_Date"], format="mixed", dayfirst=True, errors="coerce").dt.strftime("%Y-%m-%d").fillna("INVALID_DATE")

# --- SKILL 2: TRANSFORMATION (Converting messy text into usable numbers & categories) ---
# Remove currency symbols/commas and convert to numeric
df["Clean_Amount"] = df["Order_Amount"].astype(str).str.replace(r"[^\d.-]", "", regex=True).astype(float)

# Create a new Customer Tier column based on spend
df["Customer_Tier"] = df["Clean_Amount"].apply(
    lambda x: "VIP" if x >= 1500 else ("Standard" if x > 0 else "Invalid_Order")
)

# --- SKILL 3: DATA VALIDATION (Flagging rows that fail quality rules) ---
email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
df["Valid_Email"] = df["Email"].astype(str).str.match(email_pattern)
df["Row_Status"] = df.apply(
    lambda r: "PASS" if (r["Clean_Phone"] not in ["MISSING", "INVALID_PHONE"]
                         and r["Valid_Email"]
                         and r["Clean_Date"] != "INVALID_DATE"
                         and r["Clean_Amount"] > 0) else "NEEDS_REVIEW",
    axis=1
)

# Save clean output and display summary
final_cols = ["Clean_Name", "Clean_Phone", "Email", "Clean_Date", "Clean_Amount", "Customer_Tier", "Row_Status"]
df[final_cols].to_csv("Validated_Client_Data.csv", index=False)

print("=== VALIDATED & NORMALIZED OUTPUT ===")
print(df[final_cols].to_string(index=False))
print("\nSaved to Validated_Client_Data.csv!")
