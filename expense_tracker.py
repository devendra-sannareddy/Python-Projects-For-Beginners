
import json
import os

FILE_NAME = "expenses.json"

# Load existing expenses
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        expenses = json.load(file)
else:
    expenses = []


# Add a new expense
def add_expense():
    amount = float(input("Enter expense amount: "))
    category = input("Enter expense category: ")
    description = input("Enter expense description: ")

    expense = {
        "amount": amount,
        "category": category,
        "description": description
    }

    expenses.append(expense)

    save_expenses()
    print("Expense added successfully!")


# Save expenses to JSON file
def save_expenses():
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# View all expenses
def view_expenses():
    if not expenses:
        print("No expenses found.")
        return

    print("\n----- All Expenses -----")

    for index, expense in enumerate(expenses, start=1):
        print("\nExpense Number:", index)
        print("Amount:", expense["amount"])
        print("Category:", expense["category"])
        print("Description:", expense["description"])


# Calculate total expenses
def total_expenses():
    total = sum(expense["amount"] for expense in expenses)
    print("Total Expenses: ₹", total)


# Search expenses by category
def search_expense():
    category = input("Enter category to search: ").lower()
    found = False

    for expense in expenses:
        if expense["category"].lower() == category:
            print("\nAmount:", expense["amount"])
            print("Category:", expense["category"])
            print("Description:", expense["description"])
            found = True

    if not found:
        print("No expenses found in this category.")


# Delete an expense
def delete_expense():
    view_expenses()

    if not expenses:
        return

    try:
        number = int(input("Enter expense number to delete: "))

        if 1 <= number <= len(expenses):
            expenses.pop(number - 1)
            save_expenses()
            print("Expense deleted successfully!")
        else:
            print("Invalid expense number.")

    except ValueError:
        print("Please enter a valid number.")


# Main menu
while True:
    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Expense")
    print("4. Calculate Total Expenses")
    print("5. Delete Expense")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        search_expense()
    elif choice == "4":
        total_expenses()
    elif choice == "5":
        delete_expense()
    elif choice == "6":
        print("Thank you for using Personal Expense Tracker!")
        break
    else:
        print("Invalid choice. Please try again.")
