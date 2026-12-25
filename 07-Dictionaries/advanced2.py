# %%

inventory = {
    "LAP¨-001": {"name": "Laptop", "quantity": 5, "price": 2500.0},
    "MON¨-001": {"name": "Monitor", "quantity": 12, "price": 650.0},
    "KBD¨-001": {"name": "Keyboard", "quantity": 25, "price": 120.0},
    "SCN¨-001": {"name": "Barcode", "quantity": 0, "price": 340.0},
    "MSE¨-001": {"name": "Mouse", "quantity": 8, "price": 45.0},
    "PRT¨-001": {"name": "Printer", "quantity": 3, "price": 480.0},
    
}

reorder_level = 10

print("=" * 40)
print("INVENTORY BY SKU")
print("=" * 40)


total_value = 0.0
for sku, item in inventory.items():
    value = item["quantity"] * item["price"]
    total_value += value
    print(f"{sku} | {item['name']} | {item['quantity']} | {value:.2f} TND")


print("-" * 40)
print(f"Product: {len(inventory)}")
print(f"Total value: {total_value:.2f} TND")
print("-" * 40)

while True:
    sku = input("SKU to receive stock (or done):").strip().upper()

    if sku == "DONE":
        break


    if sku not in inventory:
        print(f"{sku} is not in the inventory.")
        continue

    received = int(input("Quantity received: "))

    if received <= 0:
        print("Quantity must be above 0.")
        continue

    inventory[sku]["quantity"] += received
    print(f"{sku} now has {inventory [sku]['quantity']} units.")

print("-" * 40)
print("Low stock after receiving")
low_count = 0
for sku, item in inventory.items():
    if item["quantity"] < reorder_level:
        print(f"-{sku} {item['name']} ({item['quantity']} units)")
        low_count += 1

if low_count == 0:
    print("None")
print("=" * 40 )
   
# %%
