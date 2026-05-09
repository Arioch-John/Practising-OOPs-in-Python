class Vehicle:
    def __init__ (self, make, model, year, rental_rate):
        self.make = make
        self.model = model
        self.year = year
        self.rental_rate = rental_rate

    def display_info(self):
        print(f"{self.make} {self.model}, {self.year} has a rental rate of ${self.rental_rate} ")


class Car(Vehicle):
    def __init__ (self, make, model, year, rental_rate, num_doors):
        super(). __init__ (make, model, year, rental_rate)
        self.num_doors = num_doors
    
    def calculate_rental_cost(self, days):
        return self.rental_rate * days


class MotorCycle(Vehicle):
    def __init__ (self, make, model, year, rental_rate, has_sidecar):
        super(). __init__ (make, model, year, rental_rate)
        self.has_sidecar = has_sidecar
    
    def calculate_rental_cost(self, days):
        return self.rental_rate * days


class RentalManager:
    def __init__ (self):
        self.rented_vehicles = []

    def rent_vehicle(self, vehicle, days):
        cost = vehicle.calculate_rental_cost(days)
        self.rented_vehicles.append(vehicle)
        print(f"Rented {vehicle.make} {vehicle.model} for {days} days.")
        print(f"Total cost: ${cost}")

    def return_vehicle (self, vehicle):
        if vehicle in self.rented_vehicles:
            self.rented_vehicles.remove(vehicle)
            print(f"Returned {vehicle.make} {vehicle.model}.")
        else:
            print(f"This vehicle was not rented.")

    def display_rented_vehicles(self):
        print("Currently Rented Vehicles: ")
        if not self.rented_vehicles:
            print("None")
        for v in self.rented_vehicles:
            v.display_info()
    
car1 = Car("Toyota", "Corolla", 2020, 5000, 4)

bike1 = MotorCycle("Harley", "Iron 883", 2021, 3000, False)

rental_manager = RentalManager()

rental_manager.rent_vehicle(car1, 3)
rental_manager.rent_vehicle(bike1, 2)

rental_manager.display_rented_vehicles()

rental_manager.return_vehicle(car1)

rental_manager.display_rented_vehicles()
