import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# Database
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT,
    amount REAL
)
""")

conn.commit()

# Functions
def add_expense():
    category = category_entry.get()
    amount = amount_entry.get()

    if category == "" or amount == "":
        messagebox.showerror("Error", "Fill all fields")
        return

    cursor.execute(
        "INSERT INTO expenses(category, amount) VALUES(?, ?)",
        (category, float(amount))
    )

    conn.commit()
    load_data()

    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)


def delete_expense():
    selected = tree.selection()

    if not selected:
        return

    item = tree.item(selected[0])
    expense_id = item["values"][0]

    cursor.execute(
        "DELETE FROM expenses WHERE id=?",
        (expense_id,)
    )

    conn.commit()
    load_data()


def load_data():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT * FROM expenses")

    total = 0

    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)
        total += row[2]

    total_label.config(text=f"Total: ₹{total}")


# GUI
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("600x400")

tk.Label(root, text="Category").pack()

category_entry = tk.Entry(root)
category_entry.pack()

tk.Label(root, text="Amount").pack()

amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Button(
    root,
    text="Add Expense",
    command=add_expense
).pack(pady=5)

tree = ttk.Treeview(
    root,
    columns=("ID", "Category", "Amount"),
    show="headings"
)

tree.heading("ID", text="ID")
tree.heading("Category", text="Category")
tree.heading("Amount", text="Amount")

tree.pack(fill="both", expand=True)

tk.Button(
    root,
    text="Delete Selected",
    command=delete_expense
).pack(pady=5)

total_label = tk.Label(root, text="Total: ₹0")
total_label.pack()

load_data()

root.mainloop()