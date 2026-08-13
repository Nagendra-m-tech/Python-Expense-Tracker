# ============================================================
# PYTHON MINI PROJECT
# EXPENSE TRACKER
# ============================================================

import csv
import os

FILE_NAME = "expenses.csv"


# ------------------------------------------------------------
# CREATE FILE
# ------------------------------------------------------------

def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Date",
                "Category",
                "Description",
                "Amount"
            ])


# ------------------------------------------------------------
# ADD EXPENSE
# ------------------------------------------------------------

def add_expense():

    print("\n========== ADD EXPENSE ==========")

    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than 0.")
            return

    except ValueError:
        print("Please enter a valid amount.")
        return

    with open(FILE_NAME, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            date,
            category,
            description,
            amount
        ])

    print("Expense added successfully!")


# ------------------------------------------------------------
# VIEW EXPENSES
# ------------------------------------------------------------

def view_expenses():

    print("\n========== ALL EXPENSES ==========")

    with open(FILE_NAME, "r") as file:

        reader = csv.DictReader(file)

        expenses = list(reader)

        if not expenses:
            print("No expenses found.")
            return

        for index, expense in enumerate(expenses, start=1):

            print(
                f"{index}. "
                f"Date: {expense['Date']} | "
                f"Category: {expense['Category']} | "
                f"Description: {expense['Description']} | "
                f"Amount: ₹{float(expense['Amount']):.2f}"
            )


# ------------------------------------------------------------
# TOTAL EXPENSE
# ------------------------------------------------------------

def total_expense():

    total = 0

    with open(FILE_NAME, "r") as file:

        reader = csv.DictReader(file)

        for expense in reader:

            total += float(expense["Amount"])

    print("\n========== TOTAL EXPENSE ==========")

    print(
        f"Total Expense: ₹{total:.2f}"
    )


# ------------------------------------------------------------
# CATEGORY SUMMARY
# ------------------------------------------------------------

def category_summary():

    print("\n========== CATEGORY SUMMARY ==========")

    category_totals = {}

    with open(FILE_NAME, "r") as file:

        reader = csv.DictReader(file)

        for expense in reader:

            category = expense["Category"]
            amount = float(expense["Amount"])

            if category in category_totals:

                category_totals[category] += amount

            else:

                category_totals[category] = amount

    if not category_totals:

        print("No expenses found.")
        return

    for category, amount in category_totals.items():

        print(
            f"{category}: ₹{amount:.2f}"
        )


# ------------------------------------------------------------
# SEARCH BY CATEGORY
# ------------------------------------------------------------

def search_category():

    print("\n========== SEARCH EXPENSE ==========")

    search = input(
        "Enter category to search: "
    ).lower()

    found = False

    with open(FILE_NAME, "r") as file:

        reader = csv.DictReader(file)

        for expense in reader:

            if expense["Category"].lower() == search:

                print(
                    f"Date: {expense['Date']} | "
                    f"Description: {expense['Description']} | "
                    f"Amount: ₹{float(expense['Amount']):.2f}"
                )

                found = True

    if not found:

        print(
            "No expenses found for this category."
        )


# ------------------------------------------------------------
# MAIN MENU
# ------------------------------------------------------------

def main():

    create_file()

    while True:

        print("\n")
        print("=" * 45)
        print("        PERSONAL EXPENSE TRACKER")
        print("=" * 45)

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Expense")
        print("4. Category Summary")
        print("5. Search by Category")
        print("6. Exit")

        choice = input(
            "\nEnter your choice: "
        )

        if choice == "1":

            add_expense()

        elif choice == "2":

            view_expenses()

        elif choice == "3":

            total_expense()

        elif choice == "4":

            category_summary()

        elif choice == "5":

            search_category()

        elif choice == "6":

            print(
                "\nThank you for using "
                "Expense Tracker!"
            )

            break

        else:

            print(
                "\nInvalid choice. "
                "Please try again."
            )


# ------------------------------------------------------------
# START PROGRAM
# ------------------------------------------------------------

if __name__ == "__main__":
    main()
