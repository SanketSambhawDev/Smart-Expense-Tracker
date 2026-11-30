
import csv
import os
from datetime import datetime


def add_expense():
    file_exists = os.path.exists("expense.csv")

    with open("expense.csv", "a", newline="") as files:
        data = csv.writer(files)

        if not file_exists:
            data.writerow(["Date", "Category", "Amount", "Description"])

        choice = "yes"

        while choice == "yes":

            date = input("Enter the date (DD/MM/YYYY): ")

            while True:
                try:
                    datetime.strptime(date, "%d/%m/%Y")
                    break
                except ValueError:
                    date = input("Invalid date! Enter again (DD/MM/YYYY): ")

            while True:
                category = input("Enter the category: ").strip()

                if category:
                    break
                else:
                    print("Category cannot be empty!")

            while True:
                try:
                    amount = int(input("Enter the amount: "))

                    if amount > 0:
                        break
                    else:
                        print("Amount must be greater than zero!")

                except ValueError:
                    print("Invalid input! Please enter a number.")

            while True:
                description = input("Enter the description: ").strip()

                if description:
                    break
                else:
                    print("Description cannot be empty!")

            data.writerow([date, category, amount, description])

            choice = input("Add another expense? (yes/no): ").lower()

def view_expenses():
    with open("expense.csv", "r") as files:
        data = csv.reader(files)
        header = next(data, None)

        if header is None:
            print("No expenses found!")
            return

        print("\nAll Expenses:")
        print(f"{'Date':<15} {'Category':<15} {'Amount':>10}   {'Description':<25}")

        found = False

        for rows in data:
            print(f"{rows[0]:<15} {rows[1]:<15} {rows[2]:>10}   {rows[3]:<25}")
            found = True

        if not found:
            print("No expenses recorded yet!")

def search_expenses():
    with open("expense.csv", "r") as files:
        data = csv.reader(files)
        header = next(data, None)

        if header is None:
            print("No expenses found!")
            return

        while True:
            search_category = input("Enter category to search: ").strip().lower()

            if search_category:
                break
            else:
                print("Search category cannot be empty!")

        print(f"\nExpenses in category: {search_category}")

        found = False

        for rows in data:
            if rows[1].lower() == search_category:
                print(f"{rows[0]:<15} {rows[1]:<15} {rows[2]:>10}   {rows[3]:<25}")
                found = True

        if not found:
            print("No expenses found in this category.")

def category_summary():
    expense_summary = {}

    with open("expense.csv", "r") as files:
        data = csv.reader(files)
        header = next(data, None)

        if header is None:
            print("No expenses found!")
            return

        for rows in data:
            category = rows[1].lower()
            amount = int(rows[2])

            if category in expense_summary:
                expense_summary[category] += amount
            else:
                expense_summary[category] = amount

        if not expense_summary:
            print("No expenses recorded yet!")
            return        


    print("\nCategory-wise Expense Summary:")

    for category, total in expense_summary.items():
        print(f"{category:<15} ₹{total}")



def edit_expense():
    expenses = []

    with open("expense.csv", "r", newline="") as files:
        data = csv.reader(files)
        header = next(data, None)

        if header is None:
            print("No expenses found!")
            return

        expenses = list(data)

    if not expenses:
        print("No expenses recorded yet!")
        return

    print("\nSelect an expense to edit:")

    for index, rows in enumerate(expenses, start=1):
        print(f"{index}. {rows[0]:<15} {rows[1]:<15} {rows[2]:>10}   {rows[3]}")

    while True:
        try:
            choice = int(input("\nEnter expense number: "))

            if 1 <= choice <= len(expenses):
                break
            else:
                print("Invalid expense number!")

        except ValueError:
            print("Please enter a valid number.")

    expense = expenses[choice - 1]

    print("\nPress Enter to keep the existing value.")

    date = input(f"Date ({expense[0]}): ").strip()
    if date:
        while True:
            try:
                datetime.strptime(date, "%d/%m/%Y")
                expense[0] = date
                break
            except ValueError:
                date = input("Invalid date! Enter again (DD/MM/YYYY): ").strip()

    category = input(f"Category ({expense[1]}): ").strip()
    if category:
        expense[1] = category

    while True:
        amount = input(f"Amount ({expense[2]}): ").strip()

        if not amount:
            break

        try:
            amount = int(amount)

            if amount > 0:
                expense[2] = str(amount)
                break
            else:
                print("Amount must be greater than zero!")

        except ValueError:
            print("Please enter a valid number.")

    description = input(f"Description ({expense[3]}): ").strip()
    if description:
        expense[3] = description

    with open("expense.csv", "w", newline="") as files:
        data = csv.writer(files)
        data.writerow(header)
        data.writerows(expenses)

    print("\nExpense updated successfully!")



def delete_expense():
    with open("expense.csv", "r", newline="") as files:
        data = csv.reader(files)
        header = next(data, None)

        if header is None:
            print("No expenses found!")
            return

        expenses = list(data)

    if not expenses:
        print("No expenses recorded yet!")
        return

    print("\nSelect an expense to delete:")

    for index, rows in enumerate(expenses, start=1):
        print(f"{index}. {rows[0]:<15} {rows[1]:<15} {rows[2]:>10}   {rows[3]}")

    while True:
        try:
            choice = int(input("\nEnter expense number: "))

            if 1 <= choice <= len(expenses):
                break
            else:
                print("Invalid expense number!")

        except ValueError:
            print("Please enter a valid number.")

    deleted = expenses.pop(choice - 1)

    with open("expense.csv", "w", newline="") as files:
        data = csv.writer(files)
        data.writerow(header)
        data.writerows(expenses)

    print(f"\nDeleted expense: {deleted[1]} - ₹{deleted[2]}")



def monthly_report():
    monthly_expenses = {}

    with open("expense.csv", "r", newline="") as files:
        data = csv.reader(files)
        header = next(data, None)

        if header is None:
            print("No expenses found!")
            return

        for rows in data:
            date = datetime.strptime(rows[0], "%d/%m/%Y")
            month_year = date.strftime("%B %Y")
            amount = int(rows[2])

            if month_year in monthly_expenses:
                monthly_expenses[month_year] += amount
            else:
                monthly_expenses[month_year] = amount

    if not monthly_expenses:
        print("No expenses recorded yet!")
        return

    print("\nMonthly Expense Report:")
    print(f"{'Month':<20} {'Total Expense':>15}")
    print("-" * 37)

    for month, total in sorted(monthly_expenses.items(),
                               key=lambda item: datetime.strptime(item[0], "%B %Y")):
        print(f"{month:<20} ₹{total:>14}")

