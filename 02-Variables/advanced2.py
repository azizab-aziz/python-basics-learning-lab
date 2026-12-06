sku = "KBD-001"
product_name = "Keyboard"
location = "A-03"
price = 120.0
quantity_before = 15
received = 10
currency = "TND"

quantity_now = quantity_before + received
value_before = price * quantity_before
value_after = price * quantity_now
value_added = value_after - value_before

print("=" *40)
print(f"stock update - {sku} {product_name}")
print("=" *40)
print(f"Location: {location}")
print(f"Unit price: {price:.2f} {currency}")
print(f"Quantity before: {quantity_before}")
print(f"Received: {received}")
print(f"Quantity now: {quantity_now}")
print("=" *40)
print(f"Value before: {value_before:.2f} {currency}")
print(f"Value after: {value_after:.2f} {currency}")
print(f"Value added: {value_added:.2f} {currency}")
print("=" * 40)