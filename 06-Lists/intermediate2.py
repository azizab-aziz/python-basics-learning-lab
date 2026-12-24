print("Warehouse Management Learning Lab")
print("Topic 06 - Lists")
print("-" * 40)

skus = ["LAP-001", "Mon-001", "KBD-001"]

print("SKUs: ", skus)
print("First SKU:", skus[0])
print("Number of SKUs:", len(skus))
print("-" * 40)

skus.append("SCN-001")
skus.append("MSE-001")
print("After receiving two new products:", skus)
print("Number of SKUs:", len(skus))
print("-" * 40)

skus.remove("KBD-001")
print("After removing KBD-001:", skus)
print("-" * 40)


print("All SKUs")
for sku in skus:
    print(sku)
print("-" * 40)
print("Is MON-001 in the list?", "MON-001" in skus)
print("Is MON-001 in the list?", "PRT-001" in skus)



