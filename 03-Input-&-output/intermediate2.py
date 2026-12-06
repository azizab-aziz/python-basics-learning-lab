print("Warehouse Management learning Lab")
print("Topic 03 - Input and output")
print("-" * 40)

sku = input("SKU (for examle MON-001): ")
product_name = input("Product name :")
location = input("Location (for example A-02):")
received_by = input("Received by: ")

print("-" * 40)
print("Receiving note")
print("SKU:", sku)
print("Product:", product_name)
print("Location:", location)
print("Received:", received_by)
print("-" * 40)

print(f"{received_by} received {product_name} ({sku}) at {location}.")
print("Type returned by input():", type(sku))