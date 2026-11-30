
from expense import (
    add_expense,
    view_expenses,
    search_expenses,
    category_summary,
    edit_expense,
    delete_expense,
    monthly_report
)

while True:
    print("============================")
    print("     SMART EXPENSE TRACKER")
    print("============================")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expenses")
    print("4. Category-wise Summary")
    print("5. Edit Expense")
    print("6. Delete Expense")
    print("7. Monthly Expense Report")
    print("8. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        search_expenses()

    elif choice == "4":
        category_summary()

    elif choice == "5":
        edit_expense()

    elif choice == "6":
        delete_expense()

    elif choice == "7":
        monthly_report()

    elif choice == "8":
        print("Exiting Smart Expense Tracker...")
        break

    else:
        print("Invalid choice! Please try again.")
