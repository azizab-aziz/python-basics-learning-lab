print("=" * 40)
print("RECEIVING SESSION")
print("=" * 40)

lines = 0
total_units = 0
total_value = 0.0

while True:
    sku = input("SKU (or done to finish): ")

    if sku == "done":
        break

    quantity = int(input("Quantity: "))
    price = float(input("Unit price (TND): "))

    if quantity <= 0 or price < 0:
        print("Invalid line: quantity must be above 0 and price cannot be negative.")
        continue

    line_value = quantity * price
    lines += 1
    total_units += quantity
    total_value += line_value


    print(f"{sku}: {quantity} x {price:.2f} = {line_value:.2f} TND")

print("-" * 40)
print(f"Lines received: {lines}")
print(f"Total units: {total_units}")
print(f"Total value: {total_value:.2f} TND")
print("=" * 40)