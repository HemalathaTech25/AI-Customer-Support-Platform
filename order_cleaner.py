def clean_customer_name(raw_name):
    return raw_name.strip().title()

def clean_phone(raw_phone):
    digits = "".join(ch for ch in raw_phone if ch.isdigit())
    if len(digits) == 10:
        return f"+91-{digits}"
    return "INVALID NUMBER"

print("=== Messy E-Commerce Order Cleaner ===")

raw_orders = [
    {"name": "  hemalatha r ", "phone": "98765 43210"},
    {"name": "ARUN KUMAR  ", "phone": "91234-56789"},
    {"name": "  priya s", "phone": "12345"}
]

for order in raw_orders:
    fixed_name = clean_customer_name(order["name"])
    fixed_phone = clean_phone(order["phone"])
    print(f"Customer: {fixed_name:<15} | Phone: {fixed_phone}")
