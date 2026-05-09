class Room:
    def __init__ (self, room_number, room_type, price_per_night):
        self.room_number = room_number
        self.room_type = room_type
        self.price_per_night = price_per_night
        self.is_booked = False
    
    def book_room(self):
        self.is_booked = True
        print(f"You have book the room {self.room_number}, type: {self.room_type}.")

    def checkout_room(self):
        if self.is_booked:
            self.is_booked = False
            print(f"Room {self.room_number} has been checked out.")
        else:
            print(f"Room {self.room_number} wasn't booked to be checked out.")
    
    def display_info(self):
        status = "Booked" if self.is_booked is True else "Available"
        print(f"Room {self.room_number} is a {self.room_type} Room, costing ${self.price_per_night} for one night. Status- {status}") 


class SingleRoom(Room):

    def calculate_cost(self):
        cost = self.price_per_night
        print(f"Room {self.room_number} is a Single room and costs ${cost} for one night.")
        return cost

    def display_info(self):
        status = "Booked" if self.is_booked is True else "Available"
        print(f"Room {self.room_number} is a {self.room_type} Room and can accomodate upto 2 persons. Room will cost you ${self.price_per_night} every night.")
        print(f"It is {status}.")


class DoubleRoom(Room):

    def calculate_cost(self):
        cost = self.price_per_night + 150
        print(f"Room {self.room_number} is a Double room and costs ${cost} for one night.")
        return cost
    
    def display_info(self):
        status = "Booked" if self.is_booked is True else "Available"
        print(f"Room {self.room_number} is a {self.room_type} Room and can accomodate upto 3 persons. Room will cost you ${self.price_per_night + 150} every night.")
        print(f"It is {status}.")


class Suite(Room):

    def calculate_cost(self):
        cost = self.price_per_night + 500
        print(f"Room {self.room_number} is a Suite and costs ${cost} for one night")
        return cost
    
    def display_info(self):
        status = "Booked" if self.is_booked is True else "Available"
        print(f"Room {self.room_number} is a {self.room_type} Room and can accomodate upto 5 persons. Suite will cost you ${self.price_per_night + 500} every night.")
        print(f"It is {status}.")


class Guest:
    def __init__ (self, name, email, phone_number):
        self.name = name
        self.email = email
        self.phone_number = phone_number
        self.booked_room = None

    def view_booking_details(self):
        if self.booked_room:
            print(f"Guest- {self.name} has booked the room, {self.booked_room.room_number} of type {self.booked_room.room_type}.")
        else:
            print(f"Guest {self.name} has not booked any room yet.")


class HotelManager:
    def __init__ (self):
        self.rooms_list = []
        self.revenue = 0

    def add_room(self, room):
        self.rooms_list.append(room)
    
    def show_available_rooms(self):
        for room in self.rooms_list:
            if not room.is_booked:
                print("This Room is available to be booked.")
            else:
                print("This room is already booked.")
            room.display_info()

    def book_room_for_guest(self, room_number, guest):
        for room in self.rooms_list:
            if room.room_number == room_number and not room.is_booked:
                room.book_room()
                guest.booked_room = room
                self.revenue += room.calculate_cost()
                print(f"Room {room.room_number} is booked by guest {guest.name}.")
                return 
            else:
                print(f"Room cannot be booked.")

    def checkout_guest(self, guest):
        if guest.booked_room:
            guest.booked_room.checkout_room()
            print(f"{guest.name} have checked out of the room, {guest.booked_room.room_number}.")
            guest.booked_room = None
        else:
            print(f"{guest.name} didn't check in yet to check out.")
        
    def calculate_total_revenue(self):
        print(f"Total Revenue Generataed is ${self.revenue}.")
        return self.revenue
    
manager = HotelManager()

room1 = SingleRoom(101, "Single", 100)

room2 = DoubleRoom(102, "Double", 200)

room3 = Suite(103, "Suite", 300)

manager.add_room(room1)
manager.add_room(room2)
manager.add_room(room3)

guest1 = Guest("Alice", "alice@example.com", "1234567890")
guest2 = Guest("Bob", "bob@example.com", "0987654321")

manager.show_available_rooms()

manager.book_room_for_guest(101, guest1)
manager.book_room_for_guest(102, guest2)

guest1.view_booking_details()
guest2.view_booking_details()

manager.checkout_guest(guest1)

manager.show_available_rooms()

manager.calculate_total_revenue()