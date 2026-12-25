
import csv
import os
import json

EXPENSE_FILE = "expenses.csv"
BUDGET_FILE = "budgets.json"


def initialize_files():

    if not os.path.exists(EXPENSE_FILE):
        with open(EXPENSE_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])

    if not os.path.exists(BUDGET_FILE):
        with open(BUDGET_FILE, "w") as file:
            json.dump({}, file)


def add_expense(date, category, amount, description):

    with open(EXPENSE_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("\nExpense added successfully!")


def get_expenses():

    expenses = []

    with open(EXPENSE_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["Amount"] = float(row["Amount"])
            expenses.append(row)

    return expenses


def set_budget(month, amount):

    with open(BUDGET_FILE, "r") as file:
        budgets = json.load(file)

    budgets[month] = amount

    with open(BUDGET_FILE, "w") as file:
        json.dump(budgets, file, indent=4)

    print("\nMonthly budget saved successfully!")


def get_budget(month):

    with open(BUDGET_FILE, "r") as file:
        budgets = json.load(file)

    return budgets.get(month, 0)
