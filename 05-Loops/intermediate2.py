print("Warehouse Management Learning Lab")
print("Topic 05 - Loops")
print("-" * 40)

print("Location")
for number in range(1,7):
    print(f"A-0{number}")
print("-" * 40)

print("Odd locations")
for number in range(1,7,2):
    print(f"A-0{number}")
print("-" * 40)

pallet_size = 24
total_units = 0

print("Receiving 5 pallets")
for pallet in range(1,6):
    total_units += pallet_size
    print(f"Pallet {pallet}: +{pallet_size} units, total {total_units}")
print("-" * 40)

stock = 12
pick_size = 13

print("Piking 4 orders")
for order in range(1,5):
    stock -= pick_size
    print(f"Order {order}: -{pick_size} units, stock left  {stock}")
print("-" * 40)

print("Loops finished.")