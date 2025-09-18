import tkinter as tk
from tkinter import messagebox, simpledialog
from bank_system import BankSystem  # Assume your code is saved as bank_system.py

class BankApp:
    def __init__(self, root):
        self.root = root
        self.bank = BankSystem()
        self.admin = None

        self.root.title("Python Bank System")
        self.root.geometry("400x300")
        self.create_login_screen()

    def create_login_screen(self):
        self.clear_screen()
        tk.Label(self.root, text="Admin Login", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Username").pack()
        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack()

        tk.Label(self.root, text="Password").pack()
        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack()

        tk.Button(self.root, text="Login", command=self.admin_login).pack(pady=10)

    def admin_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        msg, admin = self.bank.admin_login(username, password)
        messagebox.showinfo("Login", msg)
        if admin:
            self.admin = admin
            self.create_admin_dashboard()

    def create_admin_dashboard(self):
        self.clear_screen()
        tk.Label(self.root, text=f"Welcome Admin {self.admin.get_first_name()} {self.admin.get_last_name()}", font=("Arial", 14)).pack(pady=10)

        tk.Button(self.root, text="1) Transfer Money", command=self.transfer_money_gui).pack(fill='x')
        tk.Button(self.root, text="2) Customer Account Operations", command=self.customer_account_operations_gui).pack(fill='x')
        tk.Button(self.root, text="3) Delete Customer", command=self.delete_customer_gui).pack(fill='x')
        tk.Button(self.root, text="4) Print All Customers", command=self.show_all_customers).pack(fill='x')
        tk.Button(self.root, text="5) Create New Customer Account", command=self.create_account_gui).pack(fill='x')
        tk.Button(self.root, text="6) Generate Management Report", command=self.generate_report_gui).pack(fill='x')
        tk.Button(self.root, text="7) Sign Out", command=self.create_login_screen).pack(pady=10)

    def transfer_money_gui(self):
        sender_lname = simpledialog.askstring("Input", "Sender's Last Name:")
        receiver_lname = simpledialog.askstring("Input", "Receiver's Last Name:")
        receiver_acc_no = simpledialog.askstring("Input", "Receiver's Account Number:")
        amount = simpledialog.askfloat("Input", "Amount to Transfer:")

        if sender_lname and receiver_lname and receiver_acc_no and amount is not None:
           result = self.bank.transferMoney(sender_lname, receiver_lname, receiver_acc_no, amount)
           messagebox.showinfo("Transfer Result", result)
        else:
            messagebox.showwarning("Missing Input", "Please enter all fields.")


    def create_account_gui(self):
        fname = simpledialog.askstring("Input", "First Name:")
        lname = simpledialog.askstring("Input", "Last Name:")
        address = [
            simpledialog.askstring("Input", "Address Line 1:"),
            simpledialog.askstring("Input", "Address Line 2:"),
            simpledialog.askstring("Input", "City:"),
            simpledialog.askstring("Input", "Country:")
        ]
        balance = simpledialog.askfloat("Input", "Initial Balance:")

        acc_type = simpledialog.askinteger("Input", "Account Type:\n1) Savings\n2) Current\n3) Premium")
        if acc_type == 1:
            from customer_account import SavingsAccount
            acc = SavingsAccount(fname, lname, address, 0, balance)
        elif acc_type == 2:
            from customer_account import CurrentAccount
            acc = CurrentAccount(fname, lname, address, 0, balance)
        elif acc_type == 3:
            from customer_account import PremiumAccount
            acc = PremiumAccount(fname, lname, address, 0, balance)
        else:
            from customer_account import CustomerAccount
            acc = CustomerAccount(fname, lname, address, 0, balance)

        self.bank.accounts_list.append(acc)
        self.bank.save_bank_data()
        messagebox.showinfo("Account", f"Account for {fname} created successfully!")

    def show_all_customers(self):
        self.clear_screen()
        tk.Label(self.root, text="All Customers", font=("Arial", 14)).pack(pady=10)
        for acc in self.bank.accounts_list:
            detail = f"{acc.get_account_no()} - {acc.get_first_name()} {acc.get_last_name()} - £{acc.get_balance():.2f}"
            tk.Label(self.root, text=detail).pack(anchor='w')
        tk.Button(self.root, text="Back", command=self.create_admin_dashboard).pack(pady=20)

    def customer_account_operations_gui(self):
        lname = simpledialog.askstring("Input", "Enter customer's last name:")
        customer = self.bank.search_customers_by_name(lname)
        if customer:
            customer.print_details()
            messagebox.showinfo("Details", f"Balance: £{customer.get_balance():.2f}")
        else:
            messagebox.showwarning("Not Found", "Customer not found.")

    def delete_customer_gui(self):
        lname = simpledialog.askstring("Input", "Enter last name of customer to delete:")
        customer = self.bank.search_customers_by_name(lname)
        if customer:
            self.bank.accounts_list.remove(customer)
            self.bank.save_bank_data()
            messagebox.showinfo("Deleted", f"Customer {lname} has been deleted.")
        else:
            messagebox.showwarning("Not Found", f"No customer with last name {lname}.")

    def generate_report_gui(self):
        report_lines = []

        total_customers = len(self.bank.accounts_list)
        total_balance = sum(c.get_balance() for c in self.bank.accounts_list)
        total_interest = sum(c.get_balance() * c.get_interest_rate() for c in self.bank.accounts_list if c.get_balance() > 0)
        total_overdrafts = sum(abs(c.get_balance()) for c in self.bank.accounts_list if c.get_balance() < 0)

        report_lines.append(f"Total Customers: {total_customers}")
        report_lines.append(f"Total Money in System: £{total_balance:.2f}")
        report_lines.append(f"Total Interest Payable (Year): £{total_interest:.2f}")
        report_lines.append(f"Total Overdrafts Taken: £{total_overdrafts:.2f}")
        report_lines.append("")

        account_types = {}
        for c in self.bank.accounts_list:
            acc_type = c.get_account_type()
            if acc_type not in account_types:
                account_types[acc_type] = {"count": 0, "balance": 0}
            account_types[acc_type]["count"] += 1
            account_types[acc_type]["balance"] += c.get_balance()

        for acc_type, data in account_types.items():
            report_lines.append(f"{acc_type}: {data['count']} accounts, £{data['balance']:.2f} total")

        messagebox.showinfo("Management Report", "\n".join(report_lines))

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = BankApp(root)
    root.mainloop()

