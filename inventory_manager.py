import json

FILE_NAME = "inventory.json"

def load_inventory():
    try:
        with open(FILE_NAME, mode="r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"Shoes": 10, "Bag": 5, "Watch": 8}

def save_inventory(data):
    with open(FILE_NAME, mode="w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

inventory = load_inventory()

while True:
    print("\n=== Store Inventory Manager ===")
    print("1. View Stock")
    print("2. Add / Update Product Stock")
    print("3. Record a Sale (Reduce Stock)")
    print("4. Exit")
    
    choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
        print("\n--- Current Stock ---")
        for item, qty in inventory.items():
            status = "LOW STOCK!" if qty < 3 else "In Stock"
            print(f"{item:<12}: {qty} units ({status})")

    elif choice == "2":
        item = input("Enter product name: ").strip().title()
        qty = int(input("Enter quantity to add: "))
        inventory[item] = inventory.get(item, 0) + qty
        save_inventory(inventory)
        print(f"Updated {item}! New stock: {inventory[item]}")

    elif choice == "3":
        item = input("Enter sold product name: ").strip().title()
        if item in inventory and inventory[item] > 0:
            sold = int(input("How many units sold? "))
            if sold <= inventory[item]:
                inventory[item] -= sold
                save_inventory(inventory)
                print(f"Sale recorded! Remaining {item}: {inventory[item]}")
            else:
                print(f"Error: Only {inventory[item]} units available!")
        else:
            print("Product out of stock or not found.")

    elif choice == "4":
        save_inventory(inventory)
        print("Inventory saved to inventory.json. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")
