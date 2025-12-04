import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

# --- Configuration & File Handling ---
DATA_FILE = "budget_data.json"
DEFAULT_DATA = {
    "net_pay": 1100.00,
    "fun_money_cap": 350.00,  # The limit for "Fun" before skimming to savings
    "invisible_savings": 275.00,
    "yearly_bills": [
        {"name": "Progressive Ins", "cost": 69.85},
        {"name": "Amazon Prime", "cost": 18.75},
        {"name": "WeMod", "cost": 31.00},
        {"name": "SLR", "cost": 6.75}
    ],
    "monthly_bills": [
        {"name": "Comcast", "cost": 149.00},
        {"name": "Snoopy Grooming", "cost": 75.34},
        {"name": "Phone (US Mobile)", "cost": 23.00},
        {"name": "YouTube Premium", "cost": 13.99}
    ],
    "card_expenses": [
        {"name": "Mos Gym", "cost": 255.00},
        {"name": "Food (Walmart)", "cost": 125.00},
        {"name": "Gas", "cost": 15.00}
    ],
    "history": []
}

class BudgetApp:
    def __init__(self, root):
        self.root = root
        self.root.title("2026 Budget Dashboard (Python Edition)")
        self.root.geometry("1000x700")
        self.data = self.load_data()
        
        # Styles
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure("Card.TFrame", background="white", relief="raised")
        self.style.configure("Header.TLabel", font=("Segoe UI", 12, "bold"), background="white")
        self.style.configure("BigNumber.TLabel", font=("Consolas", 20, "bold"), background="white")
        self.style.configure("Money.TLabel", font=("Consolas", 10), background="white")
        self.style.configure("Alert.TLabel", font=("Segoe UI", 10, "bold"), foreground="#d9534f", background="white")
        self.style.configure("Success.TLabel", font=("Segoe UI", 10, "bold"), foreground="#5cb85c", background="white")

        self.setup_ui()
        self.calculate_budget()

    def load_data(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, 'r') as f:
                    return json.load(f)
            except:
                return DEFAULT_DATA
        return DEFAULT_DATA

    def save_data(self):
        with open(DATA_FILE, 'w') as f:
            json.dump(self.data, f, indent=4)
        self.calculate_budget()

    def setup_ui(self):
        # Main Layout
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- Top Section: Input ---
        input_frame = ttk.Frame(main_frame)
        input_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(input_frame, text="ENTER NET PAY: $", font=("Segoe UI", 14)).pack(side=tk.LEFT)
        
        self.net_pay_var = tk.DoubleVar(value=self.data["net_pay"])
        self.net_pay_entry = ttk.Entry(input_frame, textvariable=self.net_pay_var, font=("Consolas", 14), width=10)
        self.net_pay_entry.pack(side=tk.LEFT, padx=5)
        self.net_pay_entry.bind('<KeyRelease>', lambda e: self.calculate_budget())
        
        ttk.Button(input_frame, text="Log Paycheck", command=self.log_paycheck).pack(side=tk.LEFT, padx=10)

        # --- Middle Section: Columns ---
        cols_frame = ttk.Frame(main_frame)
        cols_frame.pack(fill=tk.BOTH, expand=True)
        
        # Left Col: Checking & Deductions
        left_frame = ttk.Frame(cols_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        self.create_checking_card(left_frame)

        # Right Col: Transfer & Fun
        right_frame = ttk.Frame(cols_frame)
        right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.create_transfer_card(right_frame)

        # --- Bottom Section: Settings ---
        settings_frame = ttk.LabelFrame(main_frame, text="Quick Settings", padding="10")
        settings_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(settings_frame, text="Fun Money Cap: $").pack(side=tk.LEFT)
        self.cap_var = tk.DoubleVar(value=self.data.get("fun_money_cap", 350.0))
        ttk.Entry(settings_frame, textvariable=self.cap_var, width=8).pack(side=tk.LEFT, padx=5)
        ttk.Button(settings_frame, text="Update Cap", command=self.update_cap).pack(side=tk.LEFT)

    def create_checking_card(self, parent):
        frame = ttk.Frame(parent, style="Card.TFrame", padding="15")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="1. STAY IN CHECKING", style="Header.TLabel", foreground="#337ab7").pack(anchor="w")
        ttk.Separator(frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=5)
        
        # Dynamic List Container
        self.checking_list = ttk.Frame(frame, style="Card.TFrame")
        self.checking_list.pack(fill=tk.BOTH, expand=True)
        
        # Total Label
        self.checking_total_lbl = ttk.Label(frame, text="TOTAL HELD: $0.00", style="Alert.TLabel")
        self.checking_total_lbl.pack(anchor="e", pady=10)

    def create_transfer_card(self, parent):
        frame = ttk.Frame(parent, style="Card.TFrame", padding="15")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="2. TRANSFER TO CARD", style="Header.TLabel", foreground="#5cb85c").pack(anchor="w")
        ttk.Separator(frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=5)
        
        self.transfer_lbl = ttk.Label(frame, text="$0.00", style="BigNumber.TLabel", foreground="#5cb85c")
        self.transfer_lbl.pack(pady=10)
        
        ttk.Label(frame, text="3. SPENDING PLAN (ON CARD)", style="Header.TLabel", foreground="#f0ad4e").pack(anchor="w", pady=(20, 0))
        ttk.Separator(frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=5)
        
        # Card List Container
        self.card_list = ttk.Frame(frame, style="Card.TFrame")
        self.card_list.pack(fill=tk.BOTH, expand=True)
        
        # Result Container
        res_frame = ttk.Frame(frame, style="Card.TFrame", padding="10")
        res_frame.pack(fill=tk.X, pady=10)
        
        self.fun_money_lbl = ttk.Label(res_frame, text="FUN MONEY: $0.00", font=("Segoe UI", 16, "bold"), background="white")
        self.fun_money_lbl.pack(anchor="w")
        
        self.overflow_lbl = ttk.Label(res_frame, text="OVERFLOW SAVINGS: $0.00", font=("Segoe UI", 12, "bold"), foreground="#d9534f", background="white")
        self.overflow_lbl.pack(anchor="w")
        ttk.Label(res_frame, text="(Move this to Tax/Loan Fund)", font=("Segoe UI", 8), foreground="gray", background="white").pack(anchor="w")

    def refresh_lists(self):
        # Clear existing widgets
        for widget in self.checking_list.winfo_children(): widget.destroy()
        for widget in self.card_list.winfo_children(): widget.destroy()
        
        # Helper to add row
        def add_row(parent, name, cost, color="black"):
            row = ttk.Frame(parent, style="Card.TFrame")
            row.pack(fill=tk.X, pady=2)
            ttk.Label(row, text=name, style="Money.TLabel", foreground=color).pack(side=tk.LEFT)
            ttk.Label(row, text=f"-${cost:.2f}", style="Money.TLabel", foreground=color).pack(side=tk.RIGHT)

        # Checking Items
        add_row(self.checking_list, "Invisible Savings", self.data["invisible_savings"], "purple")
        
        yearly_total = sum(x["cost"] for x in self.data["yearly_bills"])
        add_row(self.checking_list, "Yearly Funds (Sinking)", yearly_total)
        
        monthly_total = sum(x["cost"] for x in self.data["monthly_bills"])
        monthly_reserve = monthly_total / 2
        add_row(self.checking_list, f"Bill Reserve (Monthly/2)", monthly_reserve)

        # Card Items
        for item in self.data["card_expenses"]:
            add_row(self.card_list, item["name"], item["cost"])

    def calculate_budget(self):
        try:
            net_pay = self.net_pay_var.get()
        except:
            net_pay = 0.0

        # 1. Checking Deductions
        inv_savings = self.data["invisible_savings"]
        yearly_total = sum(x["cost"] for x in self.data["yearly_bills"])
        monthly_reserve = sum(x["cost"] for x in self.data["monthly_bills"]) / 2
        
        total_checking_hold = inv_savings + yearly_total + monthly_reserve
        
        # 2. Transfer Amount
        transfer = max(0, net_pay - total_checking_hold)
        
        # 3. Card Expenses
        card_fixed = sum(x["cost"] for x in self.data["card_expenses"])
        
        # 4. Gross Fun Money
        gross_fun = max(0, transfer - card_fixed)
        
        # 5. Overflow Logic
        cap = self.data.get("fun_money_cap", 350.0)
        
        if gross_fun > cap:
            final_fun = cap
            overflow = gross_fun - cap
        else:
            final_fun = gross_fun
            overflow = 0.0

        # Update UI Labels
        self.refresh_lists()
        self.checking_total_lbl.config(text=f"TOTAL HELD: ${total_checking_hold:.2f}")
        self.transfer_lbl.config(text=f"${transfer:.2f}")
        
        self.fun_money_lbl.config(text=f"FUN MONEY: ${final_fun:.2f}")
        if overflow > 0:
            self.overflow_lbl.config(text=f"EXTRA SAVINGS: ${overflow:.2f}", foreground="#5cb85c")
            self.fun_money_lbl.config(foreground="#333") # Normal color
        else:
            self.overflow_lbl.config(text="EXTRA SAVINGS: $0.00", foreground="#ccc")
            self.fun_money_lbl.config(foreground="#337ab7") # Blue if standard

        # Save current calculation state for logging
        self.current_calc = {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "net": net_pay,
            "transfer": transfer,
            "fun": final_fun,
            "overflow": overflow
        }

    def update_cap(self):
        try:
            new_cap = self.cap_var.get()
            self.data["fun_money_cap"] = new_cap
            self.save_data()
            messagebox.showinfo("Success", f"Fun Money Cap updated to ${new_cap:.2f}")
        except:
            messagebox.showerror("Error", "Invalid Amount")

    def log_paycheck(self):
        if hasattr(self, 'current_calc'):
            self.data["history"].insert(0, self.current_calc)
            self.save_data()
            messagebox.showinfo("Logged", "Paycheck saved to history!")

if __name__ == "__main__":
    root = tk.Tk()
    app = BudgetApp(root)
    root.mainloop()