product =  {
    "sku": "Mon-001",
    "name":"Monitor",
    "location": "A-02",
    "quantity":12,
    "price": 650.0,

}

print("warehouse Management Learning Lab")
print("Topic 07 - Dictionaries")
print("-" * 40)

print("Product:", product)
print("Name:", product["name"])
print("Quantity:", product["quantity"])
print("-" * 40)

product["quantity"] = 20
product["supplier"] = "TechSupply"
print("After receiving stock and adding a supplier:")
print(product)
print("-" * 40)

del product["supplier"]
print("Fields after removing the supplier:" , len(product))
print("-" * 40)

print("All fields")
for key, value in product.items():
    print(f"{key}: {value}")