class BankAccount:
    def __init__ (self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print (f"{self.account_holder} added ${amount} to the balance.")

    def withdraw(self, amount):
        self.balance -= amount
        print( f"{self.account_holder} caashed out the following ${amount} amount.")

    def display_balance(self):
        print(f"Owner {self.account_holder}")
        print(f"Balance {self.balance}")

acc1 = BankAccount("Alice", 1000)

acc1.deposit(500)

acc1.withdraw(200)

acc1.display_balance()