import datetime as dt


class Vehicle:
    def __init__ (self, vehicle_number, vehicle_type):
        self.vehicle_number = vehicle_number
        self.entry_time = dt.datetime.now()
        self.exit_time = None
        self.vehicle_type = vehicle_type
        self.parking_fee = 0

    def display_info(self):
        print(f"{self.vehicle_type}- {self.vehicle_number} | Entry Time: {self.entry_time.strftime("%d-%m-%Y %H:%M:%S")}.")

    def enter(self):
        entering_time = self.entry_time.strftime("%d-%m-%Y %H-%M-%S")
        print(f"{self.vehicle_type} having vehicle number {self.vehicle_number} entered at the time {entering_time}.")
        return entering_time

    def exit(self):
        if self.entry_time:
            self.exit_time = dt.datetime.now()
            exiting_time = self.exit_time.strftime("%d-%m-%Y %H-%M-%S")
            print(f"{self.vehicle_type} having vehicle number {self.vehicle_number} exited at the time {exiting_time}")
        else:
            print(f"{self.vehicle_type} having vehicle number {self.vehicle_number} has no entry record.")

    def get_duration(self):
        if self.exit_time is None:
            return None
        duration = self.exit_time - self.entry_time
        return duration
    
    def duration_in_hours(self):
        duration = self.get_duration()
        if duration:
            hours = round(duration.total_seconds() / 3600, 2)
            print(f"{self.vehicle_type} having vehicle number {self.vehicle_number} was parked for {hours} hours.")
            return hours
        return 0


class Bike(Vehicle):

    def get_parking_fee(self):
        hours = self.duration_in_hours()
        fee = round(hours * 30)
        print(f"Parking Fee for Bike {self.vehicle_number}: ${fee}")
        return fee
    

class Car(Vehicle):
    
    def get_parking_fee(self):
        hours = self.duration_in_hours()
        fee = round(hours * 50)
        print(f"Parking Fee for Car {self.vehicle_number}: ${fee}")
        return fee    

class Truck(Vehicle):

    def get_parking_fee(self):
        hours = self.duration_in_hours()
        fee = round(hours * 100)
        print(f"Parking Fee for Truck {self.vehicle_number}: ${fee}")
        return fee    

class ParkingLot:
    def __init__ (self):
        self.parked_vehicles = {}
        self.parking_history = []
    
    def add_vehicle(self, vehicle):
        self.parked_vehicles[vehicle.vehicle_number] = vehicle
        vehicle.enter()

    def remove_vehicle(self, vehicle_number):
        if vehicle_number in self.parked_vehicles:
            vehicle = self.parked_vehicles.get(vehicle_number)
            vehicle.exit()
            vehicle.get_parking_fee()
            self.parking_history.append(vehicle)
            del self.parked_vehicles[vehicle_number]
            print("Vehicle removed and added to the history.")
        else:
            print("Vehicle not found in the parking lot.")

    def show_current_vehicles(self):
        if not self.parked_vehicles:
            print("No vehicles are currently parked.")
        else: 
            for vehicle in self.parked_vehicles.values():
                vehicle.display_info()

    def show_history(self):
        if not self.parking_history:
            print("This vehicle did not exit yet.")
        else:
            for vehicle in self.parking_history:
                print(f"{vehicle.vehicle_type}- {vehicle.vehicle_number} | Entry: {vehicle.entry_time.strftime("%d-%m-%Y %H:%M:%S")} | Exit:{vehicle.exit_time.strftime("%d-%m-%Y %H:%M:%S")} ")


def parking_lot_CLI():
    lot = ParkingLot()
    print("Welcome to the Parking Lot system!")
    user = input("Enter your name: ")
    print(f"\n Hello {user}! please type 'help' to see available commands.")

    while True:
        cmd = input(">> ").strip().lower()
        if cmd == "add":
            vehicle_number = input("Enter Vehicle Number: ").strip()
            vehicle_type = input("Enter your Vehicle type (bike/ car/ truck): ").strip().lower()
            if vehicle_type == "bike":
                vehicle = Bike(vehicle_number, "Bike")
            elif vehicle_type == "car":
                vehicle = Car(vehicle_number, "Car")
            elif vehicle_type == "truck":
                vehicle = Truck(vehicle_number, "Truck")
            else:
                print("Invalid vehicle type.")
                continue
            lot.add_vehicle(vehicle)

        elif cmd == "remove":
            vehicle_number = input("Enter Vehicle Number to remove: ").strip()
            lot.remove_vehicle(vehicle)
        elif cmd == "show":
            lot.show_current_vehicles()
        elif cmd == "history":
            lot.show_history()
        elif cmd == "help":
            print("""
    Commands:
                  add-                        Allows you to add a vehicle
                  remove-                  Removes an already parked vehicle, Exits
                  show-                     Shows all the currently parked vehicles
                  history-                  Shows the exited vehicles
                  exit-                       Exits the Programme
                  """)
        elif cmd == "exit":
            print("GoodBye!")
            break
        else:
            print("Invalid Command. Please type 'help' to view available commands.")

parking_lot_CLI()