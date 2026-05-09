class Vehicle:
    def __init__ (self, vehicle_id, brand, price_per_day):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.price_per_day = price_per_day
        self.is_rented = False
    
    def rent(self):
        self.is_rented = True
        print(f"Vechicle having ID {self.vehicle_id} and brand {self.brand} has been rented for a rate of ${self.price_per_day} per day.")

    def return_vehicle (self):
        self.is_rented = False
        print(f"This Vehicle is available to be booked.")

    def display_info(self):
        print(f"Vehicle having Vehicle Id {self.vehicle_id}, Brand {self.brand} costs ${self.price_per_day} per day.")


class Car(Vehicle):
    def __init__ (self, vehicle_id, brand, price_per_day, seats):
        super(). __init__ (vehicle_id, brand, price_per_day)
        self.seats = seats
    
    def display_info(self):
        print(f"Car having Vehicle Id {self.vehicle_id}, Brand {self.brand} costs ${self.price_per_day} per day. It has {self.seats} seats")


class Bike(Vehicle):
    def __init__ (self, vehicle_id, brand, price_per_day, bike_type):
        super(). __init__ ( vehicle_id, brand, price_per_day)
        self.bike_type = bike_type 
    
    def display_info(self):
        print(f"Bike having Vehicle Id {self.vehicle_id}, Brand {self.brand} is a {self.bike_type} bike and costs ${self.price_per_day} per day.")


class Customer:
    def __init__ (self, name, license_number):
        self.name = name
        self.license_number = license_number
        self.rented_vehicle = None

    def rent_vehicle(self, vehicle, days):
        if not self.rented_vehicle:
            vehicle.rent()
            self.rented_vehicle = vehicle
            self.days = days
            vehicle.rent
            print(f"{self.name} has rented {vehicle.brand} (ID: {vehicle.vehicle_id}) for {days} days.")
        else:
            print(f"{self.name} already has a rented vehicle.")

    def return_vehicle(self):
        if self.rented_vehicle:
            self.rented_vehicle.return_vehicle()
            print(f"{self.name} has returned the vehicle. ")
            self.rented_vehicle = None
            self.days = 0
        else:
            print(f"{self.name} has no rented vehicle to return.")

    def view_rental_details(self):
        if self.rented_vehicle:
            print(f"{self.name} (License: {self.license_number}) rented the Vehicle ID {self.rented_vehicle.vehicle_id} for {self.days} days. ")
        else:
            print(f"{self.name} has not rented any vehicles.")

class RentalService:
    def __init__ (self):
        self.vehicle_list = []
        self.revenue = 0

    def add_vehicle(self, vehicle):
        self.vehicle_list.append(vehicle)
    
    def show_available_vehicles(self):
        print("Available Vehicles: ")
        for vehicle in self.vehicle_list:
            if not vehicle.is_rented:
                vehicle.display_info()
            else:
                print("This vehicle is already rented.")
        return
    
    def rent_vehicle_to_customer(self, vehicle_id, customer, days):
        for vehicle in self.vehicle_list:
            if vehicle.vehicle_id == vehicle_id:
                if not vehicle.is_rented:
                    customer.rent_vehicle(vehicle, days)
                    self.revenue = vehicle.price_per_day * days
                    return self.revenue 
                else:
                    print("It is already rented.")
                    return
        print("Vehicle not found.")

    def return_vehicle_from_customer(self, customer):
        if customer.rented_vehicle:
            customer.return_vehicle()
        else:
            print(f"{customer} did not rent any vehicle to return it.")

    def calculate_total_revenue(self):
        print(f"Total revenue generated is: ${self.revenue}")


car1 = Car("C001", "Toyota", 50, 5)
bike1 = Bike("B001", "Yamaha", 30, "Sport")

customer1 = Customer("Alice", "L12345")

service = RentalService()

service.add_vehicle(car1)
service.add_vehicle(bike1)

service.show_available_vehicles()

service.rent_vehicle_to_customer("C001", customer1, 3)

customer1.view_rental_details()

service.return_vehicle_from_customer(customer1)

service.calculate_total_revenue()