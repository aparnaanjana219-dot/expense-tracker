
from datetime import date

from expense_manager import (
    initialize_files,
    add_expense,
    get_expenses,
    set_budget,
    get_budget
)

from reports import (
    monthly_summary,
    category_summary,
    highest_category,
    check_budget,
    sort_expenses,
    spending_chart
)


def get_month():
    while True:
        month = input("Enter month (YYYY-MM): ")

        try:
            date.fromisoformat(month + "-01")
            return month
        except ValueError:
            print("Invalid month! Use YYYY-MM format.")


def add_new_expense():
    print("\n----- ADD NEW EXPENSE -----")

    while True:
        expense_date = input(
            "Enter date (YYYY-MM-DD) or press Enter for today: "
        )

        if expense_date == "":
            expense_date = date.today().isoformat()

        try:
            date.fromisoformat(expense_date)
            break
        except ValueError:
            print("Invalid date! Please try again.")

    category = input(
        "Enter category (Food, Travel, Shopping, Bills, Others): "
    )

    while True:
        try:
            amount = float(input("Enter amount (Rs.): "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            break

        except ValueError:
            print("Please enter a valid amount.")

    description = input("Enter description: ")

    add_expense(expense_date, category, amount, description)


def view_all_expenses():
    expenses = get_expenses()

    print("\n----- ALL EXPENSES -----")

    if not expenses:
        print("No expenses recorded.")
        return

    for expense in expenses:
        print(
            expense["Date"],
            "|", expense["Category"],
            "| Rs.", round(expense["Amount"], 2),
            "|", expense["Description"]
        )


def main():
    initialize_files()

    while True:
        print("\n==================================")
        print("     PERSONAL EXPENSE TRACKER")
        print("==================================")

        print("1. Add a New Expense")
        print("2. View All Expenses")
        print("3. View Monthly Summary")
        print("4. Set Monthly Budget")
        print("5. Check Budget Status")
        print("6. Highest Spending Category")
        print("7. Category-wise Summary")
        print("8. Sort Expenses")
        print("9. Spending Chart")
        print("10. Exit")

        print("==================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_new_expense()

        elif choice == "2":
            view_all_expenses()

        elif choice == "3":
            month = get_month()
            expenses = get_expenses()
            monthly_summary(expenses, month)

        elif choice == "4":
            month = get_month()

            try:
                amount = float(input("Enter monthly budget (Rs.): "))

                if amount <= 0:
                    print("Budget must be greater than zero.")
                    continue

                set_budget(month, amount)

            except ValueError:
                print("Please enter a valid budget.")

        elif choice == "5":
            month = get_month()
            expenses = get_expenses()

            total = monthly_summary(expenses, month)
            budget = get_budget(month)

            check_budget(total, budget)

        elif choice == "6":
            month = get_month()
            expenses = get_expenses()

            highest_category(expenses, month)

        elif choice == "7":
            month = get_month()
            expenses = get_expenses()

            category_summary(expenses, month)

        elif choice == "8":
            expenses = get_expenses()
            sort_expenses(expenses)

        elif choice == "9":
            month = get_month()
            expenses = get_expenses()

            spending_chart(expenses, month)

        elif choice == "10":
            print("\nThank you for using Personal Expense Tracker!")
            break

        else:
            print("\nInvalid choice! Please enter a number from 1 to 10.")


if __name__ == "__main__":
    main()
