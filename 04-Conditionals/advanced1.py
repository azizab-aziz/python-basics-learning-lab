quantity = int(input("Enter quantity:"))
reorder_level = 10

if quantity == 0:
    print("Quantity cannot be negative.")
elif quantity == 0:
    print("Out of stock")
elif quantity < reorder_level:
    print("Low stock. Reorder required.")
else:
    print("Stock is sufficient.")

