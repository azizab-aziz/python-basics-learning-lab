product_name = input("Product name: ")
price = float(input("Product price: "))
quantity = int(input("Product quantity: "))

total = price * quantity

print(f"{quantity} * {product_name} = {total:.2f} TND")