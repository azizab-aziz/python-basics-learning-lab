inventory  = [
    {"name": "Laptop", "quantity": 12, "price": 2500},
    {"name": "Monitor", "quantity":5, "price": 700},
    {"name": "Keyboard", "quantity":20, "price":120}
]

total_value = 0

for product in inventory:
    value = product["quantity"] * product["price"]
    total_value += value

    print(f"{product['name']}: {value:.2f} TND")

print(f"Total inventory value: {total_value:.2f} TND")