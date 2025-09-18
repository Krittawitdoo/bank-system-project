
class CustomerAccount:
    def __init__(self, fname, lname, address, account_no, balance):
        self.fname = fname
        self.lname = lname
        self.address = address
        self.account_no = account_no
        self.balance = float(balance)
        self.account_type = "Standard"
        self.interest_rate = 0.01
        self.overdraft_limit = 0.0
      
  
    
    def display_account_details(self):
        print(f"{self.account_type} for {self.fname} {self.lname}")
        print(f"Balance: £{self.balance}")
        print(f"Interest Rate: {self.interest_rate * 100}%")
        print(f"Overdraft Limit: £{self.overdraft_limit}")


    def update_first_name(self, fname):
        self.fname = fname
    
    def update_last_name(self, lname):
        self.lname = lname
                
    def get_first_name(self):
        return self.fname
    
    def get_last_name(self):
        return self.lname
        
    def update_address(self, addr):
        self.address = addr
        
    def get_address(self):
        return self.address
    
    def deposit(self, amount):
        self.balance+=amount
        
    def withdraw(self, amount):
        #ToDo
        if amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"Withdrawal successful. New balance: {self.balance:.2f}")

        
    def print_balance(self):
        print("\n The account balance is %.2f" %self.balance)
        
    def get_balance(self):
        return self.balance
    
    def get_account_no(self):
        return self.account_no
    def __str__(self):
        return f"{self.first_name} {self.last_name}, Account No: {self.account_no}, Balance: £{self.balance}"

    

    
    def get_interest_rate(self):
        return self.interest_rate
    
    def get_account_type(self):
        return self.account_type
    
    def account_menu(self):
        print ("\n Your Transaction Options Are:")
        print ("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print ("1) Deposit money")
        print ("2) Withdraw money")
        print ("3) Check balance")
        print ("4) Update customer name")
        print ("5) Update customer address")
        print ("6) Show customer details")
        print ("7) Back")
        print (" ")
        option = int(input ("Choose your option: "))
        return option
    
    def print_details(self):
        #STEP A.4.3
        print("First name: %s" %self.fname)
        print("Last name: %s" %self.lname)
        print("Account No: %s" %self.account_no)
        print("Address: %s" %self.address[0])
        print(" %s" %self.address[1])
        print(" %s" %self.address[2])
        print(" %s" %self.address[3])
        print(f"Balance: £{self.balance:.2f}")
        print(f"Interest Rate: {self.interest_rate*100:.2f}%")
        print(f"Overdraft Limit: £{abs(self.overdraft_limit):.2f}")
        print(" ")
        
        
   
    def run_account_options(self):
        loop = 1
        while loop == 1:
            choice = self.account_menu()
            if choice == 1:
                #STEP A.4.1
                amount=float(input("\n Please enter amount to be deposited"))
                self.deposit(amount)
                self.print_balance()
        
            elif choice == 2:
                #ToDo
                amount = float(input("\n Please enter amount to withdraw: "))
                self.withdraw(amount)
            
            elif choice == 3:
                #STEP A.4.4
                self.print_balance()
                
            elif choice == 4:
                #STEP A.4.2
                fname=input("\n Enter new customer first name: ")
                self.update_first_name(fname)
                sname = input("\n enter new customer last name: ")
                self.update_last_name(sname)
            elif choice == 5:
                #ToDo
                print("\nEnter new address details:")
                line1 = input("Line 1: ")
                line2 = input("Line 2: ")
                city = input("City: ")
                country = input("Country: ")
                new_address = [line1, line2, city, country]
                self.update_address(new_address)
            elif choice == 6:
                self.print_details()
            elif choice == 7:
                loop = 0
        print ("\n Exit account operations")
        
class SavingsAccount(CustomerAccount):
    def __init__(self, fname, lname, address, account_no, balance):
        super().__init__(fname, lname, address, account_no, balance)
        self.account_type = "Savings Account"
        self.interest_rate = 0.03
        self.overdraft_limit = 0.0

class CurrentAccount(CustomerAccount):
    def __init__(self, fname, lname, address, account_no, balance):
        super().__init__(fname, lname, address, account_no, balance)
        self.account_type = "Current Account"
        self.interest_rate = 0.01
        self.overdraft_limit = 500.0

class PremiumAccount(CustomerAccount):
    def __init__(self, fname, lname, address, account_no, balance):
        super().__init__(fname, lname, address, account_no, balance)
        self.account_type = "Premium Account"
        self.interest_rate = 0.05
        self.overdraft_limit = 1000.0