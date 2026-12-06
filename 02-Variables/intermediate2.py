sku = "Mon-001"
product_name = "Monitor"
location = "A-02"
quantity = 12
price = 650.0
in_stock = True


print("Warehouse Management Learning Lab")
print("Topic 02 - Variables")
print("-" * 40)

print("SKU:", sku)
print("Prodcut:", product_name)
print("Location:", quantity)
print("Price (TND):",price)
print("In stock:",in_stock)
print("-" * 40)

print("Type of sku:",type(sku))
print("Type of quantity :",type(quantity))
print("Type of price :",type(price))
print("Type of in_stock :",type(in_stock))
print("-" * 40)

quantity = 20
print("Quantity after receiving stock:", quantity)