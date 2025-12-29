import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load menu
menu = pd.read_csv("menu.csv")

def show_menu():
    print("\n--- MENU ---")
    print(menu)

def take_order():
    total_bill = 0   # total of all items

    while True:
        print("\n--- MENU ---")
        print("1. Pizza  - ₹250")
        print("2. Burger - ₹120")
        print("3. Pasta  - ₹180")
        print("4.sandwich -₹100")
        print("5. Coffee - ₹80")

        choice = int(input("\nEnter item number: "))
        quantity = int(input("Enter quantity: "))

        if choice == 1:
            item = "Pizza"
            price = 250
        elif choice == 2:
            item = "Burger"
            price = 120
        elif choice == 3:
            item = "Pasta"
            price = 180
        elif choice == 4:
            item = "sandwich"
            price = 100
        elif choice == 5:
            item = "Coffee"
            price = 80
        else:
            print("Invalid choice")
            continue   # show menu again

        item_total = price * quantity
        total_bill += item_total   # add to final bill

        print("\nAdded to order:")
        print("Item:", item)
        print("Quantity:", quantity)
        print("Item Bill: ₹", item_total)

        more = input("\nDo you want to add more items? (yes/no): ")

        if more.lower() != "yes":
            break

    print("\n--- FINAL BILL ---")
    print("Total Amount to Pay: ₹", total_bill)

    order = pd.DataFrame([[ item, quantity, total_bill]],
                          columns=["OrderID", "ItemName", "Quantity", "TotalPrice"])

    order.to_csv("orders.csv", mode='a', header=False, index=False)

    
def show_sales():
    orders = pd.read_csv("orders.csv")
    if orders.empty:
        print("No orders yet.")
        return
    print("\n--- SALES RECORD ---")
    print(orders)

def sales_analysis():
    orders = pd.read_csv("orders.csv")
    if orders.empty:
        print("No data to analyze.")
        return

    total_sales = orders["TotalPrice"].sum()
    print(f"\nTotal Sales: ₹{total_sales}")

    item_sales = orders.groupby("ItemName")["Quantity"].sum()
    print("\nItem-wise Sales:")
    print(item_sales)

def sales_graph():
    orders = pd.read_csv("orders.csv")
    if orders.empty:
        print("No data to visualize.")
        return

    item_sales = orders.groupby("ItemName")["Quantity"].sum()

    plt.figure()
    item_sales.plot(kind="bar")
    plt.xlabel("Items")
    plt.ylabel("Quantity Sold")
    plt.title("Menu Performance")
    plt.show()

def main():
    while True:
        print("\n====== RESTAURANT MANAGEMENT SYSTEM ======")
        print("1. Show Menu")
        print("2. Take Order")
        print("3. Show Sales")
        print("4. Sales Analysis")
        print("5. Sales Graph")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_menu()
        elif choice == "2":
            take_order()
        elif choice == "3":
            show_sales()
        elif choice == "4":
            sales_analysis()
        elif choice == "5":
            sales_graph()
        elif choice == "6":
            print("Thank you! Exiting...")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
