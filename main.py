import json
import os
from datetime import date

FILE_NAME = "expenses.json"

# Purane kharche load karo
expenses = []
if os.path.exists(FILE_NAME):
    with open(FILE_NAME) as f:
        expenses = json.load(f)


# File mein save karo
def save():
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=2)


# List aur total dikhao
def show():
    total = 0
    by_category = {}
    for i, e in enumerate(expenses, start=1):
        print(i, e["date"], e["title"], e["category"], e["amount"])
        total += e["amount"]
        by_category[e["category"]] = by_category.get(e["category"], 0) + e["amount"]
    print("Total:", total)
    print("By category:", by_category)


# User se details lo
def details():
    return {
        "title": input("Title: "),
        "amount": float(input("Amount: ")),
        "category": input("Category: ").lower(),
        "date": str(date.today()),
    }


# Kaunsa kharcha? Uski position do
def pick():
    show()
    number = int(input("Expense number: "))
    if number < 1 or number > len(expenses):
        raise ValueError
    return number - 1


while True:
    choice = input("\n1.Add 2.View 3.Edit 4.Delete 5.Exit: ")
    try:
        if choice == "1":
            expenses.append(details())
        elif choice == "2":
            show()
        elif choice == "3":  # Edit
            i = pick()
            old_date = expenses[i]["date"]
            expenses[i] = details()
            expenses[i]["date"] = old_date
        elif choice == "4":  # Delete
            expenses.pop(pick())
        elif choice == "5":
            break
        save()
    except ValueError:
        print("Invalid input, try again.")
