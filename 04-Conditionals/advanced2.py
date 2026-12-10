print("-" * 40)
print("STOCK CHEK")
print("-" * 40)

sku = input("sku: ")
quantity = int(input("quantity: "))
reorder_level = int(input("Reorder level: "))

capacity = 100
target_level = reorder_level * 2

print("-" * 40)

if quantity < 0 or reorder_level < 0 :
    print("Quantity and reorder level cannot be negative.")
elif quantity > capacity:
    print(f"Warning: {quantity} is above the location capacity of {capacity}.")
elif quantity == 0:
    print(f"{sku}: OUT OF STOCK .Order {target_level} units.")
elif quantity < reorder_level:
    to_order = target_level - quantity
    print(f"{sku}: LOW STOCK. Order {to_order} units.")
else:
    print(f"{sku}: stock is sufficient.")

print("-" * 40)


                          