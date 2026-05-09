class Room:
    def __init__ (self, room_number, room_type, price):
        self.room_number = room_number
        self.room_type = room_type
        self.price = price
        self.is_booked = False

    def display_info(self):
        print(f"Room {self.room_number}  ({self.room_type}) - ${self.price}")

    def book_room(self):
        self.is_booked = True
        print(f"Room {self.room_number} has now been booked.")

    def cancel_bookings(self):
        self.is_booked = False
        print(f"Room {self.room_number} booking has now been cancelled.")


class Hotel:
    def __init__ (self, name):
        self.name = name
        self.rooms = []
        self.revenue = 0

    def add_room(self, room):
        self.rooms.append(room)

    def show_available_rooms(self):
        print("Available rooms: ")
        for room in self.rooms:
            if not room.is_booked:
                room.display_info()

    def book_room_by_number(self, room_number):
        for room in self.rooms:
            if room.room_number == room_number and not room.is_booked:
                room.book_room()
                self.revenue += room.price 
                return
            print("Room is either not available or already booked")
    
    def cancel_booking(self, room_number):
        for room in self.rooms:
            if room.room_number == room_number and room.is_booked:
                room.cancel_bookings()
            return
        print("Room is either not booked or does not exist")
             
    def calculate_revenue(self):
        print(f"Total revenue: {self.revenue}")

room1 = Room(101, "Single", 3000)
room2 = Room(102, "Double", 5000)
room3 = Room(103, "Suite", 8000)

my_hotel = Hotel("Royal Palace")

my_hotel.add_room(room1)
my_hotel.add_room(room2)
my_hotel.add_room(room3)

my_hotel.show_available_rooms()

my_hotel.book_room_by_number(102)
my_hotel.book_room_by_number(103)

my_hotel.cancel_booking(102)

my_hotel.calculate_revenue()