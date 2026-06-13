from customer import add_customer
from product import add_product
from order import place_order

while True:

    print("\nE-Commerce System")
    print("1 Add Customer")
    print("2 Add Product")
    print("3 Place Order")
    print("4 Exit")

    choice=input("Enter Choice: ")

    if choice=="1":
        add_customer()

    elif choice=="2":
        add_product()

    elif choice=="3":
        place_order()

    elif choice=="4":
        break

    else:
        print("Invalid Choice")