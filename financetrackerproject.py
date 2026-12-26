import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import csv
import os

class FinanceTracker:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("💰 Personal Finance Tracker")
        self.root.geometry("1050x720")
        self.root.configure(bg="#f4f4f4")
        
        # Data storage (list of dictionaries)
        self.transactions = []
        self.data_file = "finance_data.csv"
        
        self.load_data()          # Load from CSV
        self.setup_ui()
    
    def setup_ui(self):
        # Title
        title = tk.Label(self.root, text="💰 Personal Finance Tracker", 
                        font=("Helvetica", 26, "bold"), bg="#f4f4f4", fg="#2c3e50")
        title.pack(pady=15)

        # Main container
        main_frame = tk.Frame(self.root, bg="#f4f4f4")
        main_frame.pack(fill="both", expand=True, padx=25, pady=10)

        # ================= LEFT PANEL: Add Transaction =================
        left_panel = tk.LabelFrame(main_frame, text=" ➕ Add New Transaction", 
                                  font=("Helvetica", 12, "bold"), padx=20, pady=20, bg="#ffffff")
        left_panel.pack(side="left", fill="y", padx=(0, 15))

        # Transaction Type
        tk.Label(left_panel, text="Type:", font=("Helvetica", 11)).grid(row=0, column=0, sticky="w", pady=8)
        self.trans_type = ttk.Combobox(left_panel, values=["Income", "Expense"], state="readonly", width=27, font=("Helvetica", 10))
        self.trans_type.set("Expense")
        self.trans_type.grid(row=0, column=1, pady=8, padx=10)

        # Amount
        tk.Label(left_panel, text="Amount (₹):", font=("Helvetica", 11)).grid(row=1, column=0, sticky="w", pady=8)
        self.amount_var = tk.DoubleVar(value=0.0)
        amount_entry = tk.Entry(left_panel, textvariable=self.amount_var, width=30, font=("Helvetica", 11))
        amount_entry.grid(row=1, column=1, pady=8, padx=10)

        # Category
        tk.Label(left_panel, text="Category:", font=("Helvetica", 11)).grid(row=2, column=0, sticky="w", pady=8)
        self.category_var = tk.StringVar()
        self.category_combo = ttk.Combobox(left_panel, textvariable=self.category_var, width=27, font=("Helvetica", 10))
        self.update_categories()
        self.category_combo.grid(row=2, column=1, pady=8, padx=10)

        # Description
        tk.Label(left_panel, text="Description:", font=("Helvetica", 11)).grid(row=3, column=0, sticky="w", pady=8)
        self.desc_entry = tk.Entry(left_panel, width=30, font=("Helvetica", 11))
        self.desc_entry.grid(row=3, column=1, pady=8, padx=10)

        # Date
        tk.Label(left_panel, text="Date (YYYY-MM-DD):", font=("Helvetica", 11)).grid(row=4, column=0, sticky="w", pady=8)
        self.date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        date_entry = tk.Entry(left_panel, textvariable=self.date_var, width=30, font=("Helvetica", 11))
        date_entry.grid(row=4, column=1, pady=8, padx=10)

        # Add Button
        add_btn = tk.Button(left_panel, text="Add Transaction", font=("Helvetica", 12, "bold"),
                           bg="#27ae60", fg="white", padx=30, pady=12, command=self.add_transaction)
        add_btn.grid(row=5, column=0, columnspan=2, pady=25)

        # ================= RIGHT PANEL =================
        right_panel = tk.Frame(main_frame, bg="#f4f4f4")
        right_panel.pack(side="right", fill="both", expand=True)

        # Summary Frame
        summary_frame = tk.LabelFrame(right_panel, text="📊 Account Summary", 
                                    font=("Helvetica", 12, "bold"), padx=20, pady=15, bg="#ffffff")
        summary_frame.pack(fill="x", pady=(0, 15))

        self.balance_label = tk.Label(summary_frame, text="Balance: ₹0.00", 
                                    font=("Helvetica", 20, "bold"), fg="#2980b9")
        self.balance_label.pack(pady=8)

        stats = tk.Frame(summary_frame, bg="#ffffff")
        stats.pack(fill="x")
        
        self.income_label = tk.Label(stats, text="Total Income: ₹0.00", font=("Helvetica", 11), fg="#27ae60")
        self.income_label.pack(side="left", padx=30)
        
        self.expense_label = tk.Label(stats, text="Total Expense: ₹0.00", font=("Helvetica", 11), fg="#e74c3c")
        self.expense_label.pack(side="right", padx=30)

        # Transactions List
        list_frame = tk.LabelFrame(right_panel, text="📋 All Transactions", 
                                 font=("Helvetica", 12, "bold"), padx=10, pady=10, bg="#ffffff")
        list_frame.pack(fill="both", expand=True)

        # Treeview
        columns = ("Date", "Type", "Category", "Description", "Amount")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=18)

        self.tree.heading("Date", text="Date")
        self.tree.heading("Type", text="Type")
        self.tree.heading("Category", text="Category")
        self.tree.heading("Description", text="Description")
        self.tree.heading("Amount", text="Amount (₹)")

        self.tree.column("Date", width=110, anchor="center")
        self.tree.column("Type", width=90, anchor="center")
        self.tree.column("Category", width=140)
        self.tree.column("Description", width=220)
        self.tree.column("Amount", width=120, anchor="e")

        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Bottom Buttons
        btn_frame = tk.Frame(right_panel, bg="#f4f4f4")
        btn_frame.pack(fill="x", pady=12)

        tk.Button(btn_frame, text="🗑️ Delete Selected", bg="#e74c3c", fg="white", 
                 font=("Helvetica", 10, "bold"), padx=15, pady=8, command=self.delete_transaction).pack(side="left", padx=5)
        
        tk.Button(btn_frame, text="🔄 Refresh", bg="#3498db", fg="white", 
                 font=("Helvetica", 10, "bold"), padx=15, pady=8, command=self.refresh_data).pack(side="left", padx=5)
        
        tk.Button(btn_frame, text="Exit", bg="#2c3e50", fg="white", 
                 font=("Helvetica", 10, "bold"), padx=20, pady=8, command=self.on_closing).pack(side="right", padx=5)

        # Style for Treeview
        style = ttk.Style()
        style.configure("Treeview", rowheight=25)
        style.map("Treeview", background=[('selected', '#3498db')])

        self.refresh_data()
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    def update_categories(self):
        categories = ["Food & Dining", "Transportation", "Shopping", "Rent", "Bills & Utilities", 
                     "Entertainment", "Healthcare", "Education", "Salary", "Freelance", 
                     "Investment Return", "Gifts", "Other"]
        self.category_combo['values'] = categories
        self.category_combo.set("Food & Dining")

    def add_transaction(self):
        try:
            amount = float(self.amount_var.get())
            if amount <= 0:
                raise ValueError("Amount must be greater than zero")

            trans_type = self.trans_type.get()
            category = self.category_combo.get()
            description = self.desc_entry.get().strip() or "No description"
            date_str = self.date_var.get().strip()

            # Validate date
            datetime.strptime(date_str, "%Y-%m-%d")

            transaction = {
                "date": date_str,
                "type": trans_type,
                "category": category,
                "description": description,
                "amount": amount
            }

            self.transactions.append(transaction)
            self.save_data()      # Save to CSV
            self.refresh_data()

            # Clear fields
            self.amount_var.set(0.0)
            self.desc_entry.delete(0, tk.END)

            messagebox.showinfo("Success", "Transaction added successfully!")

        except ValueError as e:
            messagebox.showerror("Input Error", f"Invalid input: {str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add transaction: {str(e)}")

    def delete_transaction(self):
        selected_items = self.tree.selection()
        if not selected_items:
            messagebox.showwarning("Warning", "Please select a transaction to delete.")
            return

        if messagebox.askyesno("Confirm", "Delete selected transaction(s)?"):
            # Delete from list (we use index stored in tags)
            indices_to_delete = []
            for item in selected_items:
                index = int(self.tree.item(item, "tags")[0])
                indices_to_delete.append(index)

            # Sort indices in reverse to avoid shifting issues
            for idx in sorted(indices_to_delete, reverse=True):
                if 0 <= idx < len(self.transactions):
                    del self.transactions[idx]

            self.save_data()
            self.refresh_data()

    def calculate_summary(self):
        income = sum(t["amount"] for t in self.transactions if t["type"] == "Income")
        expense = sum(t["amount"] for t in self.transactions if t["type"] == "Expense")
        balance = income - expense
        return income, expense, balance

    def refresh_data(self):
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Sort by date (newest first)
        sorted_trans = sorted(self.transactions, key=lambda x: x["date"], reverse=True)

        for i, trans in enumerate(sorted_trans):
            amount_str = f"₹{trans['amount']:,.2f}"
            tag = "income" if trans["type"] == "Income" else "expense"

            self.tree.insert("", tk.END, values=(
                trans["date"],
                trans["type"],
                trans["category"],
                trans["description"],
                amount_str
            ), tags=(str(i), tag))

        # Color coding
        self.tree.tag_configure("income", foreground="green")
        self.tree.tag_configure("expense", foreground="red")

        # Update summary
        income, expense, balance = self.calculate_summary()
        self.balance_label.config(text=f"Balance: ₹{balance:,.2f}", 
                                fg="green" if balance >= 0 else "red")
        self.income_label.config(text=f"Total Income: ₹{income:,.2f}")
        self.expense_label.config(text=f"Total Expense: ₹{expense:,.2f}")

    # ================= CSV FUNCTIONS (No JSON) =================
    def load_data(self):
        self.transactions = []
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, "r", newline="", encoding="utf-8") as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        row["amount"] = float(row["amount"])
                        self.transactions.append(row)
            except Exception as e:
                print(f"Error loading CSV: {e}")
                self.transactions = []

    def save_data(self):
        try:
            with open(self.data_file, "w", newline="", encoding="utf-8") as f:
                fieldnames = ["date", "type", "category", "description", "amount"]
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                for trans in self.transactions:
                    writer.writerow(trans)
        except Exception as e:
            print(f"Error saving to CSV: {e}")

    def on_closing(self):
        if messagebox.askokcancel("Exit", "Save changes and exit the application?"):
            self.save_data()
            self.root.destroy()

    def run(self):
        self.root.mainloop()


# ====================== START THE APP ======================
if __name__ == "__main__":
    app = FinanceTracker()
    app.run()