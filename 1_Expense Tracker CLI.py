import datetime as dt


class Expense:
    def __init__ (self, amount, category, description):
        self.amount = float(amount)
        self.category = category
        self.description = description
        self.date = dt.datetime.now()

    def display_info(self):
        time_instant = self.date.strftime("%D-%m-%Y %H-%M-%S")
        print(f"You are spending ${self.amount} on {self.category}- {self.description} at {time_instant}.")


class User:
    def __init__ (self, name):
        self.name = name
        self.expenses = []
    
    def add_expense(self, amount, category, description):
        expenses = Expense(amount, category, description)
        self.expenses.append(expenses)

    def view_expenses(self):
        if not self.expenses:
            print("No expense record.")
        else:
            for exp in self.expenses:
                exp.display_info()

    def total_expenses(self):
        total = sum(exp.amount for exp in self.expenses)
        print(f"Total Spent amount: ${total:.2f}.")

    def expense_by_category(self):
        if not self.expenses:
            print("No expenses recorded.")
            return
        category_summary = {}
        for exp in self.expenses:
            category_summary[exp.category] = category_summary.get(exp.category, 0) + exp.amount
        for category, total in category_summary.items():
            print(f"Spent ${total:.2f} on {category}.")


class BudgetManager:
    def __init__ (self,monthly_budget, user):
        self.monthly_budget = float(monthly_budget)
        self.user = user

    def check_budget(self):
        spent = sum(exp.amount for exp in self.user.expenses)
        remaining = self.monthly_budget - spent
        print(f"Budget: ${self.monthly_budget:.2f} | Spent: ${spent:.2f} | Remaining: ${remaining:.2f} ")

    def updaate_budget(self, new_amount):
        self.monthly_budget += new_amount
        print(f"Budget updated. New monthly Budget: ${self.monthly_budget:.2f}.")

def expense_tracker_CLI():
    name = input("Enter Your name: ")
    user = User(name)
    budget_amt = float(input("Enter your monthly Budget: "))
    budget = BudgetManager(budget_amt, user)
    print(f"\nWelcome {name}! \nPlease type 'help' for available commands.")
    while True:
        cmd = input(" >>").strip().lower()
        if cmd == "log":
            try:
                amount = float(input("Amount: "))
                category = input("Category (e.g., Food, Transport): ")
                description = input("Description: ")
                user.add_expense(amount, category, description)
                print("Expense recorded.")
            except ValueError:
                print("Invalid Amount.")
        elif cmd == "view":
            user.view_expenses()
        elif cmd == "total":
            user.total_expenses()    
        elif cmd == "category":
            user.expense_by_category()
        elif cmd == "budget":
            budget.check_budget()
        elif cmd =="update budget":
            try:
                new_amt = float(input("Enter new amount: "))
                budget.updaate_budget(new_amt)
            except ValueError:
                print("Invalid Number.")
        elif cmd == "help":
            print("""
Commands:
    log-                         Log a new expense
    view-                       View all expenses
    total-                      View Total expenses
    category-                View expense by category
    budget-                   View remaining budget
    update budget-       Add to monthly budget
    quit-                       Exit the program
                  """)
        elif cmd =="quit":
            print("Exiting Expense Tracker. Goodbye! ")
            break
        else:
            print("Unknown command. Type 'help' to see options. ")
expense_tracker_CLI()