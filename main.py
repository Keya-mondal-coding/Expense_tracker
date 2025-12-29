# Expense tracker project

import datetime


def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category(like food, travel, etc.): ")
    note = input("Enter note: ")
    date = datetime.date.today()


    with open("expenses.txt", "a") as file:
        file.write(f"{date},{amount},{category},{note}\n")

    print("Expense added successfully!\n")


def view_expenses():
    try:
        with open("expenses.txt", "r") as file:
            print("\nDate | Amount | Category | Note")
            print("-" * 40)
            for line in file:
                print(line.strip())

    except FileNotFoundError:
        print("No expenses found! \n")


def total_expense():
    total = 0
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                amount = float(line.split(",")[1])
                total += amount
        print(f"\nTotal Expense: Rs.{total}")
    
    except FileNotFoundError:
        print("No expenses found!\n")


while True:
    print("\n--- Expense tracker---")
    print("1. Add Expense")
    print("2. View Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")