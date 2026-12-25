
def monthly_summary(expenses, month):
    monthly_expenses = []

    for expense in expenses:
        if expense["Date"].startswith(month):
            monthly_expenses.append(expense)

    total = sum(expense["Amount"] for expense in monthly_expenses)

    print("\n----- MONTHLY SUMMARY -----")
    print("Month:", month)
    print("Total expenses: Rs.", round(total, 2))
    print("Number of transactions:", len(monthly_expenses))

    return total


def category_summary(expenses, month):
    category_totals = {}

    for expense in expenses:
        if expense["Date"].startswith(month):
            category = expense["Category"]
            amount = expense["Amount"]

            if category in category_totals:
                category_totals[category] += amount
            else:
                category_totals[category] = amount

    print("\n----- CATEGORY-WISE SUMMARY -----")

    if not category_totals:
        print("No expenses found for this month.")
        return

    for category, amount in category_totals.items():
        print(category, ": Rs.", round(amount, 2))


def highest_category(expenses, month):
    category_totals = {}

    for expense in expenses:
        if expense["Date"].startswith(month):
            category = expense["Category"]

            category_totals[category] = (
                category_totals.get(category, 0) + expense["Amount"]
            )

    if not category_totals:
        print("\nNo expenses found for this month.")
        return

    highest = max(category_totals, key=category_totals.get)

    print("\nHighest spending category:", highest)
    print("Amount spent: Rs.", round(category_totals[highest], 2))


def check_budget(total, budget):
    print("\n----- BUDGET ANALYSIS -----")
    print("Total spending: Rs.", round(total, 2))
    print("Monthly budget: Rs.", round(budget, 2))

    if budget == 0:
        print("No budget has been set for this month.")

    elif total > budget:
        print("Budget exceeded by Rs.", round(total - budget, 2))

    else:
        print("Remaining budget: Rs.", round(budget - total, 2))


def sort_expenses(expenses):
    sorted_expenses = sorted(
        expenses,
        key=lambda expense: expense["Amount"],
        reverse=True
    )

    print("\n----- EXPENSES FROM HIGHEST TO LOWEST -----")

    if not sorted_expenses:
        print("No expenses recorded.")
        return

    for expense in sorted_expenses:
        print(
            expense["Date"],
            "|", expense["Category"],
            "| Rs.", round(expense["Amount"], 2),
            "|", expense["Description"]
        )


def spending_chart(expenses, month):
    category_totals = {}

    for expense in expenses:
        if expense["Date"].startswith(month):
            category = expense["Category"]

            category_totals[category] = (
                category_totals.get(category, 0) + expense["Amount"]
            )

    print("\n----- SPENDING CHART -----")

    if not category_totals:
        print("No expenses found for this month.")
        return

    for category, amount in category_totals.items():
        bars = int(amount / 100)
        print(category.ljust(15), "|" + "#" * bars, "Rs.", round(amount, 2))
