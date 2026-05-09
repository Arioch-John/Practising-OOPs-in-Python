class Medicine:
    def __init__ (self, name, manufacturer, price_per_unit, stock, cost_price_per_unit):
        self.name = str(name)
        self.manufacturer = str(manufacturer)
        self.price_per_unit = float(price_per_unit)
        self.stock = int(stock)
        self.cost_price_per_unit = float(cost_price_per_unit)

    def display_info(self):
        print(f"Medicine {self.name} is manufactured by {self.manufacturer}. It costs us  ${self.cost_price_per_unit}, we sell it for ${self.price_per_unit} and we have {self.stock} units available.")

    def update_stock(self, units):
        self.stock += int(units)
        return self.stock
    
    def sell(self, units):
        if self.stock <= 0:
            print(f"We do not have the medicine ({units}) you require.")
            return False
        
        revenue= self.price_per_unit * units
        print(f"We earned ${revenue}. from selling {units} unit(s) of {self.name}")
        self.stock -= units
        return True
    
    def get_profit(self, units_sold):
        profit = (self.price_per_unit - self.cost_price_per_unit) * units_sold
        return profit

class Customer:
    def __init__ (self, name, age, gender):
        self.name = str(name)
        self.age = int(age)
        self.gender = str(gender)
        self.purchased_medicines = []

    def buy_medicine(self, medicine_obj, units):
        if medicine_obj.stock <= units:
            print(f"We do not have the required amount of {medicine_obj.name}.")
        else:
            self.purchased_medicines.append((medicine_obj, units))
        return
    
    def display_info(self):
        print(f"{self.name}- {self.gender} is {self.age} years old.")
        for med, qty in self.purchased_medicines:
            print(f"{self.name} purchased {qty} unit(s) of {med.name}.")


class MedicalStore:
    def __init__ (self, total_profit):
        self.medicines = []
        self.customers = []
        self.total_revenue = 0
        self.total_profit = float(total_profit)

    def add_medicine(self, medicine_obj):
        self.medicines.append(medicine_obj)
        return self.medicines
    
    def add_customers(self, customer_obj):
        self.customers.append(customer_obj)
        return self.customers
    
    def sell_medicine(self, medicine_name, customer_name, units):
        for cus in self.customers:
            if cus.name == customer_name:
                for med in self.medicines:
                    if med.name == medicine_name:
                        if med.sell(units):
                            cus.buy_medicine(med, units)
                            self.total_revenue += med.price_per_unit * units
                            self.total_profit += med.get_profit(units)
                        return
                print("Medicine not found.")
                return
        print("Customer not found.")
    
    def calculate_totals(self):
        print(f"Total Revenue is ${self.total_revenue}")
        print(f"Total Profit is ${self.total_profit}")

    def show_all_medicines(self):
        print(f"Available Medicines are:")
        for m in self.medicines:
            m.display_info()

    def show_all_customers(self):
        print(f"Our Customers are:")
        for c in self.customers:
            c.display_info()

store = MedicalStore(0)

med1 = Medicine("Paracetamol", "Cipla", 1.5, 100, 0.9)
med2 = Medicine("Ibuprofen", "Pfizer", 2.0, 50, 1.2)

cust1 = Customer("John Doe", 30, "Male")

store.add_medicine(med1)
store.add_medicine(med2)

store.add_customers(cust1)

store.sell_medicine("Paracetamol", "John Doe", 10)
store.sell_medicine("Ibuprofen", "John Doe", 5)

store.calculate_totals()

store.show_all_medicines()

store.show_all_customers()