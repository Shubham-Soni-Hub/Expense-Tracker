import sqlite3
import matplotlib.pyplot as plt
from datetime import datetime

DB_NAME = "expenses.db"

# Initialize DB
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS expenses (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        date TEXT,
                        category TEXT,
                        amount REAL
                    )''')
    conn.commit()
    conn.close()

# Add an expense
def add_expense(date, category, amount):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("INSERT INTO expenses (date, category, amount) VALUES (?, ?, ?)",
                (date, category, amount))
    conn.commit()
    conn.close()
    print("✅ Expense added successfully!")

# View all expenses
def view_expenses():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT * FROM expenses")
    rows = cur.fetchall()
    conn.close()

    if not rows:
        print("No expenses found.")
        return

    print("\n📌 All Expenses:")
    print("ID | Date       | Category    | Amount")
    print("-------------------------------------")
    for row in rows:
        print(f"{row[0]} | {row[1]} | {row[2]} | ₹{row[3]:.2f}")

# Delete an expense by ID
def delete_expense(expense_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()
    conn.close()
    print("🗑 Expense deleted successfully!")

# Monthly summary with chart
def monthly_summary():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    rows = cur.fetchall()
    conn.close()

    if not rows:
        print("No expenses to summarize.")
        return

    print("\n📊 Monthly Summary:")
    for row in rows:
        print(f"{row[0]}: ₹{row[1]:.2f}")

    # Plot pie chart
    categories = [row[0] for row in rows]
    amounts = [row[1] for row in rows]
    plt.pie(amounts, labels=categories, autopct="%1.1f%%", startangle=90)
    plt.title("Expense Distribution")
    plt.show()

# Menu
def main():
    init_db()
    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Monthly Summary")
        print("5. Exit")

        choice = input("Enter choice: ")
        if choice == "1":
            date = input("Enter date (YYYY-MM-DD): ")
            category = input("Enter category: ")
            amount = float(input("Enter amount: "))
            add_expense(date, category, amount)
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            expense_id = int(input("Enter expense ID to delete: "))
            delete_expense(expense_id)
        elif choice == "4":
            monthly_summary()
        elif choice == "5":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":   
    main()
