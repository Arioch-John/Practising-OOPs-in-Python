class BankAccount:
    def __init__ (self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance +=amount
        print(f"Deposited ${amount}. New Balance: ${self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Funds.")
        else:
            self.balance -= amount
            print(f"Withdraw ${amount}. New Balance: ${self.balance}")

    def display(self):
        print(f"Account Owner: {self.owner}")
        print(f"Current Balance: ${self.balance}")

Example=BankAccount("Ayaan", 500)

Example.deposit(200)
Example.withdraw(100)

Example.display()