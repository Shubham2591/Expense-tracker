import json
import os
from datetime import date

FILE_NAME = "expenses.json"


def load_expenses():
    """Read saved expenses from the file. Return empty list if none."""
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return json.load(f)


def save_expenses(expenses):
    """Write all expenses to the file."""
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    """Ask the user for details and add a new expense."""
    title = input("What did you spend on? ").strip()
    try:
        amount = float(input("How much (in rupees)? "))
    except ValueError:
        print("Please enter a valid number.")
        return
    category = input("Category (food, travel, study, other): ").strip().lower()
    expenses.append({
        "title": title,
        "amount": amount,
        "category": category or "other",
        "date": str(date.today()),
    })
    save_expenses(expenses)
    print("Expense added.")


def view_expenses(expenses):
    """Show all expenses in a list."""
    if not expenses:
        print("No expenses yet.")
        return
    print("\nAll expenses:")
    for i, e in enumerate(expenses, start=1):
        print(f"{i}. {e['date']} | {e['title']} | {e['category']} | Rs {e['amount']:.2f}")


def show_total(expenses):
    """Show the overall total and a total for each category."""
    if not expenses:
        print("No expenses yet.")
        return
    total = sum(e["amount"] for e in expenses)
    print(f"\nTotal spent: Rs {total:.2f}")
    by_category = {}
    for e in expenses:
        by_category[e["category"]] = by_category.get(e["category"], 0) + e["amount"]
    for cat, amt in by_category.items():
        print(f"  {cat}: Rs {amt:.2f}")


def main():
    expenses = load_expenses()
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Show totals")
        print("4. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
