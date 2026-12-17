products = []

while True:
    product = input("Enter product name (or 'done'): ")

    if product.lower() == "done":
        break 

    products.append(product)

    for index, product in enumerate(products, start=1):
        print(f"{index}. {product}")