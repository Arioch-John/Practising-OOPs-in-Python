class Vehicle:
    def __init__ (self, make, model, year, base_service_cost):
        self.make = make
        self.model = model
        self.year = year
        self.base_service_cost = base_service_cost

    def calculate_service_cost(self):
        return self.base_service_cost
    
    def display_info(self):
        print(f"{self.make} {self.model}, {self.year}: base service cost is ${self.base_service_cost}.")


class Car(Vehicle):
    def __init__ (self, make, model, year, base_service_cost):
       super(). __init__ (make, model, year, base_service_cost)
       self.has_air_conditioning = True

    def calculate_service_cost(self):
        print(f"Normal service cost is: ${self.base_service_cost}")
        if self.has_air_conditioning:
            print("It will cost you a bit more.")
            cost = super().calculate_service_cost() + 500
            return cost
        else:
            print("You don't have Air Conditioner so you have to pay normal service cost.")
            return super(). calculate_service_cost()


class Truck(Vehicle):
    def __init__ (self, make, model, year, base_service_cost, load_capacity):
        super(). __init__ (make, model, year, base_service_cost)
        self.load_capacity = load_capacity

    def calculate_service_cost(self):
        cost = self.base_service_cost + 100
        print(f"The total cost is ${cost}")
        return cost


class Bike(Vehicle):
    def __init__ (self, make, model, year, base_service_cost, engine_cc):
        super(). __init__ (make, model, year, base_service_cost)
        self.engine_cc = engine_cc

    def calculate_service_cost(self):
        if self.engine_cc > 250:
            print("This will cost you $300 more.")
            cost = self.base_service_cost + 300
            return cost
        else:
            print(f"Due to this being a {self.engine_cc} CC Bike it will cost you $150 more.")
            amount = self.base_service_cost + 150
            return amount
        

class ServiceManager:
    def __init__ (self):
        self.serviced_vehicles = []

    def service_vehicle(self, vehicle):
        self.serviced_vehicles.append(vehicle)
        vehicle.display_info()
        cost = vehicle.calculate_service_cost()
        print (f"Service Cost: ${cost}")
            
    def show_all_serviced_vehicles(self):
        for vehicle in self.serviced_vehicles:
            vehicle.display_info()
        
    def calculate_total_revenue(self):
        total = 0
        for vehicles in self.serviced_vehicles:
            total += vehicles.calculate_service_cost()
        return total

car = Car("Toyota", "Camry", 2022, 2000)

truck = Truck("Volvo", "FH16", 2021, 5000, 5)

bike = Bike("Yamaha", "R3", 2023, 1000, 300)

manager = ServiceManager()

manager.service_vehicle(car)
manager.service_vehicle(truck)
manager.service_vehicle(bike)

print("All Serviced Vehicles:")
manager.show_all_serviced_vehicles()

print("Total Revenue:", manager.calculate_total_revenue())