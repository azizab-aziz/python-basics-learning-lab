print("=" * 40)
print("RECEIVING FROM")
print("=" * 40)

sku = input("SKU: ")
product_name = input("Product name: ")
price = float(input("Unit price (TND): "))
quantity_before = int(input("Quantity in stock:"))
received = int(input("Quantity received: "))

quantity_now = quantity_before + received
value_now = price * quantity_now
value_added = price * received

print("-" * 40)
print(f"Receiving report - {sku} {product_name}")
print("-" * 40)
print(f"Unit price: {price:.2f} TND")
print(f"Quantity before: {quantity_before}")
print(f"Received: {received}")
print(f"Quantity now: {quantity_now}")
print("-" * 40)
print(f"Stock value now: {value_now:.2f} TND")
print(f"Value added: {value_added:.2f} TND")
print("-" * 40)