products = []

while True:
    print("\n--- PRODUCT MENU ---")
    print("1. Add Product")
    print("2. View Products")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        quantity = int(input("Enter quantity: "))

        product = {
            "name": name,
            "price": price,
            "quantity": quantity
        }

        products.append(product)
        print("Product added successfully!")

    elif choice == 2:
        print("\n--- PRODUCTS ---")

        if len(products) == 0:
            print("No products available.")
        else:
            for product in products:
                print("Name:", product["name"])
                print("Price:", product["price"])
                print("Quantity:", product["quantity"])
                print("----------------")

    elif choice == 3:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")