from customer_account import CustomerAccount
from admin import Admin
from customer_account import CurrentAccount
from customer_account import SavingsAccount
from customer_account import PremiumAccount


import pickle

accounts_list = []
admins_list = []

class BankSystem(object):
    def __init__(self):
        self.accounts_list = []
        self.admins_list = []
        self.load_bank_data()
        
    def load_bank_data(self, filename='bank_data.pkl'):
            try:
                with open(filename, 'rb') as f:
                    data = pickle.load(f)
                    self.accounts_list = data['accounts']
                    self.admins_list = data['admins']
                print("\n Bank data loaded successfully.")
            except FileNotFoundError:
                print("\n No existing bank data found. Initializing with default data.")
                self.initialize_default_data()
            except Exception as e:
                print(f"\n Error loading bank data: {e}")
                self.initialize_default_data()
                
    def save_bank_data(self, filename='bank_data.pkl'):
             try:
                data = {
                    'accounts': self.accounts_list,
                    'admins': self.admins_list
                }
                with open(filename, 'wb') as f:
                    pickle.dump(data, f)
                print("\nBank data saved successfully.")
             except Exception as e:
                print(f"\nError saving bank data: {e}")

    def initialize_default_data(self):
        """Initialize the system with default customer and admin accounts"""
        # create customers
        account_no = 1234
        customer_1 = CustomerAccount("Adam", "Smith", ["14", "Wilcot Street", "Bath", "B5 5RT"], account_no, 5000.00)
        self.accounts_list.append(customer_1)
        
        account_no = 1235
        customer_2 = CustomerAccount("David", "White", ["60", "Holborn Viaduct", "London", "EC1A 2FD"], account_no, 3200.00)    
        self.accounts_list.append(customer_2)
 
        account_no = 1236
        customer_3 = CustomerAccount("Alice", "Churchil", ["5", "Cardigan Street", "Birmingham", "B4 7BD"], account_no, 18000.00)
        self.accounts_list.append(customer_3)

        account_no = 1237
        customer_4 = CustomerAccount("Ali", "Abdallah",["44", "Churchill Way West", "Basingstoke", "RG21 6YR"], account_no, 40.00)
        self.accounts_list.append(customer_4)
                
        # create admins
        admin_1 = Admin("Julian", "Padget", ["12", "London Road", "Birmingham", "B95 7TT"], "id1188", "1441", True)
        self.admins_list.append(admin_1)

        admin_2 = Admin("Cathy",  "Newman", ["47", "Mars Street", "Newcastle", "NE12 6TZ"], "id3313", "2442", False)
        self.admins_list.append(admin_2)
        
        # Save the initialized data
        self.save_bank_data()
        
        
    
            
            
    def create_account(self):
        # Create a new account
        fname = input("Enter first name: ")
        lname = input("Enter last name: ")
        address = []
        address.append(input("Enter address line 1: "))
        address.append(input("Enter address line 2: "))
        address.append(input("Enter city: "))
        address.append(input("Enter country: "))
        
        # Generate a new account number (simple increment)
        if self.accounts_list:
            last_account = max(self.accounts_list, key=lambda x: x.get_account_no())
            account_no = last_account.get_account_no() + 1
        else:
            account_no = 1000
            
        balance = float(input("Enter initial balance: "))
        
        # Choose account type
        print("\nChoose account type:")
        print("1) Savings Account (3% interest, no overdraft)")
        print("2) Current Account (1% interest, £500 overdraft)")
        print("3) Premium Account (5% interest, £1000 overdraft)")
        account_type = input("Enter choice (1-3): ")
        
        if account_type == '1':
            account = SavingsAccount(fname, lname, address, account_no, balance)
        elif account_type == '2':
            account = CurrentAccount(fname, lname, address, account_no, balance)
        elif account_type == '3':
            account = PremiumAccount(fname, lname, address, account_no, balance)
        else:
            print("Invalid choice. Creating standard account.")
            account = CustomerAccount(fname, lname, address, account_no, balance)
        
        # Add the account to our list
        self.accounts_list.append(account)
        print(f"Account {account_no} created successfully!")
        
        # Save changes to file
        self.save_bank_data()
        
        return account


    def search_admins_by_name(self, admin_username):
        #STEP A.2
        found_admin = None
        for a in self.admins_list:
            username = a.get_username()
            if username == admin_username:
                found_admin = a
                break
        if found_admin == None:
            print("\n The Admin %s does not exist! Try again...\n" %admin_username)
        return found_admin
    
          
        
    def search_customers_by_name(self, customer_lname):
        #STEP A.3
        found_customer = None
        for customer in self.accounts_list:
            if customer.get_last_name() == customer_lname:
                found_customer = customer
                break
        if found_customer is None:
            print("\n Last name %s does not exist! Try again...\n" % customer_lname)
        return found_customer
   
    def search_customers_by_account_no(self, account_no):
        try:
            account_no = int(account_no)
            for customer in self.accounts_list:
                if customer.get_account_no() == account_no:
                    return customer
            print(f"\n Account number {account_no} does not exist! Try again...\n")
            return None
        except ValueError:
            print("\n Invalid account number format! Try again...\n")
            return None
    
    

    def main_menu(self):
        #print the options you have
        print()
        print()
        print ("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print ("Welcome to the Python Bank System")
        print ("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print ("1) Admin login")
        print ("2) Quit Python Bank System")
        print (" ")
        option = int(input ("Choose your option: "))
        return option


    def run_main_options(self):
        loop = 1         
        while loop == 1:
            try:
                choice = self.main_menu()
                if choice == 1:
                        username = input ("\n Please input admin username: ")
                        password = input ("\n Please input admin password: ")
                        msg, admin_obj = self.admin_login(username, password)
                        print(msg)
                if admin_obj != None:
                        self.run_admin_options(admin_obj)
                elif choice == 2:
                        print ("\n Thank-You for stopping by the bank!")
                        loop = 0 
                else:
                        print("\n Invalid option. Please try again.")
            except ValueError:
                        print("\n Please enter a number!")


    def transferMoney(self, sender_lname, receiver_lname, receiver_account_no, amount):
        sender_account = None
        receiver_account = None

    # Find sender and receiver accounts
        for account in self.accounts_list:
            if account.get_last_name() == sender_lname:
                sender_account = account
            if account.get_last_name() == receiver_lname and account.get_account_no() == int(receiver_account_no):
                receiver_account = account

    # Validate sender and receiver accounts
            if sender_account is None:
                return f"Sender with last name '{sender_lname}' not found."

            if receiver_account is None:
                return f"Receiver with last name '{receiver_lname}' and account number '{receiver_account_no}' not found."

    # Validate sufficient balance
            if sender_account.get_balance() >= amount:
                sender_account.set_balance(sender_account.get_balance() - amount)
                receiver_account.set_balance(receiver_account.get_balance() + amount)
                self.save_bank_data()
                return f"Transfer of £{amount:.2f} from {sender_lname} to {receiver_lname} successful!"
            else:
                return f"Insufficient balance in {sender_lname}'s account. Available: £{sender_account.get_balance():.2f}, Required: £{amount:.2f}"

        

                
    def admin_login(self, username, password):
		  #STEP A.1
          found_admin = self.search_admins_by_name(username)
          msg = "\n Login failed"
          if found_admin != None:
              if found_admin.get_password() == password:
                  msg = "\n Login successful"
          return msg, found_admin
       

    def admin_menu(self, admin_obj):
        print(" ")
        print(f"Welcome Admin {admin_obj.get_first_name()} {admin_obj.get_last_name()}: Available options are:")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("1) Transfer money")
        print("2) Customer account operations & profile settings")
        print("3) Delete customer")
        print("4) Print all customers detail")
        print("5) Create new customer account")
        print("6) Generate management report")
        print("7) Sign out")
        print(" ")
        option = int(input("Choose your option: "))
        return option


    def run_admin_options(self, admin_obj):                                
        loop = 1
        while loop == 1:
            choice = self.admin_menu(admin_obj)
            if choice == 1:
                sender_lname = input("\n Please input sender surname: ")
                amount = float(input("\n Please input the amount to be transferred: "))
                receiver_lname = input("\n Please input receiver surname: ")
                receiver_account_no = input("\n Please input receiver account number: ")
                self.transferMoney(sender_lname, receiver_lname, receiver_account_no, amount)                    
            elif choice == 2:
                #STEP A.4
                customer_name = input("\n Please input customer surname :\n")
                customer_account = self.search_customers_by_name(customer_name)
                if customer_account != None:
                    customer_account.run_account_options()
            elif choice == 3:
                #Todo
                customer_lname = input("\n Please input customer surname to delete: ")
                customer = self.search_customers_by_name(customer_lname)
                if customer:
                 self.accounts_list.remove(customer)
                print(f"\nCustomer {customer_lname} has been deleted.")
            
            elif choice == 4:
                #Todo
                 self.print_all_accounts_details()
            
            elif choice == 5:
                 self.create_account()
            elif choice == 6:
                 self.generate_report()
            elif choice == 7:
                    loop = 0
            else:
                print("\n Invalid option. Please try again.")
  


    def print_all_accounts_details(self):
            # list related operation - move to main.py
            print(f"\n Total accounts found: {len(self.accounts_list)}")
            if len(self.accounts_list) == 0:
                print("No customer accounts to show.")
            else:
                    i = 0
                    for c in self.accounts_list:
                        i += 1
                        print('\n %d. ' % i, end=' ')
                        c.print_details()
                        print("------------------------")
                        
   
                        
    def generate_report(self):
        print("\n--- Management Report ---")
        # a) Total number of customers
        total_customers = len(self.accounts_list)
        print(f"Total Customers: {total_customers}")
        
        # b) Sum of all money in accounts
        total_balance = sum(c.get_balance() for c in self.accounts_list)
        print(f"Total Money in System: £{total_balance:.2f}")
        
        # c) Sum of interest payable for one year
        total_interest = 0
        for c in self.accounts_list:
            # Only calculate interest on positive balances
            if c.get_balance() > 0:
                interest = c.get_balance() * c.interest_rate
                total_interest += interest
        print(f"Total Interest Payable (year): £{total_interest:.2f}")
        
        # d) Total overdrafts
        total_overdrafts = 0
        for c in self.accounts_list:
            if c.get_balance() < 0:
                total_overdrafts += abs(c.get_balance())
        print(f"Total Overdrafts Taken: £{total_overdrafts:.2f}")
        
        # Additional details by account type
        print("\nBreakdown by Account Type:")
        account_types = {}
        for c in self.accounts_list:
            account_type = c.get_account_type()
            if account_type not in account_types:
                account_types[account_type] = {"count": 0, "balance": 0}
            account_types[account_type]["count"] += 1
            account_types[account_type]["balance"] += c.get_balance()
        
        for acc_type, data in account_types.items():
            print(f"{acc_type} Accounts: {data['count']} accounts with total balance £{data['balance']:.2f}")
    
     


# if you wanna run CL in terminal, please remove the ''' from these codes
'''
app = BankSystem()
app.run_main_options()

'''