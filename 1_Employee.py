class Employee:
    def __init__ (self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    def display_info(self):
        print(f"{self.name}, {self.emp_id}, {self.salary}")

class Manager(Employee):
    def __init__ (self, name, emp_id, salary, department):
        super().__init__(name, emp_id, salary)
        self.department = department

    def display_info(self):
        super().display_info()
        print(f"{self.department}")


class Developer(Employee):
    def __init__ (self, name, emp_id, salary, programming_language):
        super(). __init__ (name, emp_id, salary)
        self.programming_language = programming_language

    def display_info(self):
        super().display_info()
        print(f"Programming Language {self.programming_language}")

e1 = Manager("Ali", "M001", 90000, "Sales")
e2 = Developer("Zara", "D001", 75000, "Python")

e1.display_info()
e2.display_info()