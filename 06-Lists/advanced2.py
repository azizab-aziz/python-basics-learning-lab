print("=" * 40)
print("Stock ENTRY")
print("=" * 40)


product_names = []
quantities = []
reorder_level = 10

while True:
    name = input("Product name (or done to finish): ")

    if name.lower() == "done":
        break

    if name in product_names:
        print(f"{name} is already in the list.")
        continue

    quantity = int(input("Quantity: "))

    if quantity < 0:
        print("Quantity cannot be negative.")
        continue

    product_names.append(name)
    quantities.append(quantity)

    print("-" * 40)

    if len(product_names) == 0:
        print("No products entered.")
    else:
        print("Inventory")
        for index in range(len(product_names)):
            print(f"{index + 1}. {product_names[index]} - {quantities[index]} units")

        print("-" * 40)
        print(f"Products: {len(product_names)}")
        print(f"Total units: {sum(quantities)}")

        print("Low stock (below the reorder level of 10):")
        low_count = 0
        for index in range(len(product_names)):
            if quantities[index] < reorder_level:
                print(f"- {product_names[index]} ({quantities[index]} units)")
                low_count += 1

        if low_count == 0:
            print("None")

print("=" * 40)