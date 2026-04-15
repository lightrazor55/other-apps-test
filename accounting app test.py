import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

conn = sqlite3.connect("accounting.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    type TEXT,
    amount REAL,
    description TEXT
)
""")
conn.commit()

class AccountingPro:
    def __init__(self, root):
        self.root = root
        self.root.title("Pro Accounting App")
        self.root.geometry("900x600")

        frame = tk.Frame(root)
        frame.pack(pady=10)

        self.type_box = ttk.Combobox(frame, values=["income", "expense"], width=10)
        self.type_box.grid(row=0, column=0)
        self.type_box.set("income")

        self.amount = tk.Entry(frame, width=15)
        self.amount.grid(row=0, column=1)

        self.desc = tk.Entry(frame, width=30)
        self.desc.grid(row=0, column=2)

        tk.Button(frame, text="Add", command=self.add).grid(row=0, column=3)

        self.tree = ttk.Treeview(root, columns=("id","date","type","amount","desc"), show="headings")
        for col in ("id","date","type","amount","desc"):
            self.tree.heading(col, text=col)
        self.tree.pack(fill="both", expand=True)

        self.load()

    def add(self):
        try:
            cur.execute("""
                INSERT INTO transactions (date,type,amount,description)
                VALUES (?,?,?,?)
            """, (
                datetime.now().strftime("%Y-%m-%d %H:%M"),
                self.type_box.get(),
                float(self.amount.get()),
                self.desc.get()
            ))
            conn.commit()
            self.load()
        except:
            messagebox.showerror("Error","Invalid input")

    def load(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for row in cur.execute("SELECT * FROM transactions"):
            self.tree.insert("", "end", values=row)

root = tk.Tk()
app = AccountingPro(root)
root.mainloop()