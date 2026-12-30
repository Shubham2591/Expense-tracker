# Expense Tracker

A Python command line app to manage daily expenses and see spending by category. Data is saved in a JSON file, so it stays after you close the app.

## Features
- Add a new expense with title, amount, and category
- View all expenses with date, title, category, and amount
- Edit an existing expense
- Delete an expense
- See the total spending and a total for each category
- Date is added automatically
- Data is saved in a JSON file
- 
## Built With

- Python 3
- json module
- os module
- datetime module

## Project Structure
```
Expense-tracker/
├── main.py
├── expenses.json
└── README.md
```
The expenses.json file is created automatically when you add your first expense.

## How to Run

1. Install Python 3.
2. Download or clone this repository:
```
git clone https://github.com/Shubham2591/Expense-tracker.git
cd Expense-tracker
```
3. Run the app:
```
python main.py
```

4. Choose an option from the menu: 1 Add, 2 View, 3 Edit, 4 Delete, 5 Exit.

## Concepts Used

- Functions
- Lists and dictionaries
- File handling
- JSON data storage
- Exception handling
- Loops and conditions
- CRUD operations (create, read, update, delete)

## Objective

To build practical Python skills by making a simple real-world app for expense management and data handling.

## Author

Shubham Singh
