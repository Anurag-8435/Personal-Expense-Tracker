"""
Simple Personal Expense Tracker (SQLite - CLI)
Simplified version for semester project
Features:
1. Add Expense
2. View Expenses
3. Delete Expense
4. Category Summary
5. Pie Chart

Improvement:
Predefined categories shown in alphabetical order for easier selection.
"""

import sqlite3
import matplotlib.pyplot as plt

DB = "expenses.db"

# Predefined categories (alphabetical order)
CATEGORIES = [
    "Education",
    "Food",
    "Groceries",
    "Hospital/Medical",
    "Miscellaneous",
    "Rent",
    "Transport",
    "Utilities"
]

# ------------------------------
# Create Database and Table
# ------------------------------

def setup_database():

    conn = sqlite3.connect(DB)

    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS expenses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        category TEXT,
        amount REAL,
        description TEXT
    )
    """)

    conn.commit()

    conn.close()


# ------------------------------
# Show Categories
# ------------------------------

def choose_category():

    print("\nSelect Category:")

    for i, cat in enumerate(CATEGORIES, start=1):
        print(f"{i}. {cat}")

    choice = int(input("Enter category number: "))

    if 1 <= choice <= len(CATEGORIES):
        return CATEGORIES[choice - 1]

    else:
        print("Invalid choice, using Miscellaneous.")
        return "Miscellaneous"


# ------------------------------
# Add Expense
# ------------------------------

def add_expense():

    date = input("Enter date (YYYY-MM-DD): ")

    category = choose_category()

    amount = int(input("Enter amount: "))

    desc = input("Enter description: ")

    conn = sqlite3.connect(DB)

    cur = conn.cursor()

    cur.execute(
        "INSERT INTO expenses(date, category, amount, description) VALUES (?, ?, ?, ?)",
        (date, category, amount, desc)
    )

    conn.commit()

    conn.close()

    print("Expense added successfully!\n")


# ------------------------------
# View Expenses
# ------------------------------

def view_expenses():

    conn = sqlite3.connect(DB)

    cur = conn.cursor()

    cur.execute("SELECT * FROM expenses")

    rows = cur.fetchall()

    print("\nAll Expenses")

    print("------------------------------------------------------------")

    for r in rows:

        print(f"ID:{r[0]} | Date:{r[1]} | Cat:{r[2]} | Amt:{r[3]} | {r[4]}")

    conn.close()


# ------------------------------
# Delete Expense
# ------------------------------

def delete_expense():

    id = input("Enter expense ID to delete: ")

    conn = sqlite3.connect(DB)

    cur = conn.cursor()

    cur.execute("DELETE FROM expenses WHERE id=?", (id,))

    conn.commit()

    conn.close()

    print("Expense deleted.\n")


# ------------------------------
# Category Summary
# ------------------------------

def category_summary():

    conn = sqlite3.connect(DB)

    cur = conn.cursor()

    cur.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")

    rows = cur.fetchall()

    print("\nCategory Summary")

    print("------------------------")

    for r in rows:
        print(r[0], ":", r[1])

    conn.close()


# ------------------------------
# Pie Chart
# ------------------------------

def show_chart():

    conn = sqlite3.connect(DB)

    cur = conn.cursor()

    cur.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")

    rows = cur.fetchall()

    conn.close()

    if not rows:
        print("No data available.")
        return

    labels = [r[0] for r in rows]

    values = [r[1] for r in rows]

    plt.pie(values, labels=labels, autopct='%1.1f%%')

    plt.title("Expense Distribution")

    plt.show()


# ------------------------------
# Menu
# ------------------------------

def menu():

    while True:

        print("\n--- Personal Expense Tracker ---")

        print("1. Add Expense")

        print("2. View Expenses")

        print("3. Delete Expense")

        print("4. Category Summary")

        print("5. Show Pie Chart")

        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":

            add_expense()

        elif choice == "2":

            view_expenses()

        elif choice == "3":

            delete_expense()

        elif choice == "4":

            category_summary()

        elif choice == "5":

            show_chart()

        elif choice == "6":

            print("Goodbye!")

            break

        else:

            print("Invalid choice")


# ------------------------------
# Run Program
# ------------------------------

setup_database()

menu()
