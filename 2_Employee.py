class Employee:
    def __init__ (self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    def display_info (self):
        print(f"{self.name} has the employee id: {self.employee_id}.")


class FullTimeEmployee(Employee):
    def __init__ (self, name, employee_id, monthly_salary):
        super(). __init__ (name, employee_id)
        self.monthy_salary = monthly_salary

    def calculate_salary(self):
        return self.monthy_salary


class PartTimeEmployee(Employee):
    def __init__ (self,name, employee_id,  hourly_rate, hours_worked):
        super(). __init__ (name, employee_id)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hours_worked * self.hourly_rate
    
fte1 = FullTimeEmployee("Alice", 101, 50000)

pte1 = PartTimeEmployee("Bob", 102, 500, 40)

fte1.display_info()
print("Full Time Salary: ", fte1.calculate_salary())

pte1.display_info()
print("Part Time Employee: ", pte1.calculate_salary())