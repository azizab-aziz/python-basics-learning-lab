while True:
    price = float(input("Enter price (or -1 to stop):"))

    if price == -1:
        print("Program stopped.")
        break

    quantity = int(input("Enter quantity: "))
    total = price * quantity

    print(f"Total: {total:.2f} TND")