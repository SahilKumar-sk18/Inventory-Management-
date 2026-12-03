products = []

while True:

    print("\n========== INVENTORY MANAGEMENT SYSTEM ==========")
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Calculate Total Inventory Value")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    # 1. ADD PRODUCT
    if choice == "1":

        product_id = input("Enter Product ID: ")

        if any(p["id"] == product_id for p in products):
            print("Product ID already exists!")

        else:
            name = input("Enter Product Name: ")
            category = input("Enter Category: ")

            try:
                price = float(input("Enter Price: "))
                quantity = int(input("Enter Quantity: "))

                if price <= 0 or quantity < 0:
                    print("Invalid price or quantity!")

                else:
                    product = {
                        "id": product_id,
                        "name": name,
                        "category": category,
                        "price": price,
                        "quantity": quantity,
                    }

                    products.append(product)
                    print("Product added successfully!")

            except ValueError:
                print("Please enter valid numeric values!")

    # 2. VIEW PRODUCTS
    elif choice == "2":

        if not products:
            print("No products available!")

        else:
            print("\n--------- PRODUCT LIST ---------")

            for product in products:
                print("\nProduct ID:", product["id"])
                print("Name:", product["name"])
                print("Category:", product["category"])
                print("Price:", product["price"])
                print("Quantity:", product["quantity"])

    # 3. SEARCH PRODUCT
    elif choice == "3":

        search_id = input("Enter Product ID to search: ")

        found = False

        for product in products:
            if product["id"] == search_id:
                print("\nProduct Found!")
                print("Name:", product["name"])
                print("Category:", product["category"])
                print("Price:", product["price"])
                print("Quantity:", product["quantity"])

                found = True
                break

        if not found:
            print("Product not found!")

    # 4. UPDATE PRODUCT
    elif choice == "4":

        update_id = input("Enter Product ID to update: ")

        found = False

        for product in products:
            if product["id"] == update_id:

                print("1. Update Name")
                print("2. Update Category")
                print("3. Update Price")
                print("4. Update Quantity")

                update_choice = input("Enter your choice: ")

                if update_choice == "1":
                    product["name"] = input("Enter new name: ")

                elif update_choice == "2":
                    product["category"] = input("Enter new category: ")

                elif update_choice == "3":
                    try:
                        new_price = float(input("Enter new price: "))

                        if new_price > 0:
                            product["price"] = new_price
                            print("Price updated!")
                        else:
                            print("Price must be greater than zero!")

                    except ValueError:
                        print("Invalid price!")

                elif update_choice == "4":
                    try:
                        new_quantity = int(input("Enter new quantity: "))

                        if new_quantity >= 0:
                            product["quantity"] = new_quantity
                            print("Quantity updated!")
                        else:
                            print("Quantity cannot be negative!")

                    except ValueError:
                        print("Invalid quantity!")

                else:
                    print("Invalid update choice!")

                found = True
                break

        if not found:
            print("Product not found!")

    # 5. DELETE PRODUCT
    elif choice == "5":

        delete_id = input("Enter Product ID to delete: ")

        found = False

        for product in products:
            if product["id"] == delete_id:
                products.remove(product)
                print("Product deleted successfully!")
                found = True
                break

        if not found:
            print("Product not found!")

    # 6. TOTAL INVENTORY VALUE
    elif choice == "6":

        total_value = 0

        for product in products:
            total_value += product["price"] * product["quantity"]

        print("Total Inventory Value: ₹", total_value)

    # 7. EXIT
    elif choice == "7":

        print("Thank you for using Inventory Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
