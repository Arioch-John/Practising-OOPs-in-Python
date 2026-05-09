class Guest:
    def __init__ (self, name, room_number, nights_stayed, base_rate):
        self.name = name
        self.room_number = room_number
        self.nights_stayed = nights_stayed
        self.base_rate = base_rate

    def calculate_charges(self):
        return self.nights_stayed * self.base_rate
    
    def display_info(self):
        print(f"{self.name}: You took room, {self.room_number} and stayed for {self.nights_stayed} nights.")


class RegularGuest(Guest):

    def calculate_charges(self):
        print(f"{self.name} (Regular Guest): You have no discount.")
        return super().calculate_charges()


class VIPGuest(Guest):
    def __init__ (self, name, room_number, nights_stayed, base_rate, discount_rate):
        super(). __init__ (name, room_number, nights_stayed, base_rate)
        self.discount_rate = discount_rate

    def calculate_charges(self):
        final = self.nights_stayed * self.base_rate * (1 - self.discount_rate)
        print(f"{self.name} (VIP Guest): Discount of {int(self.discount_rate * 100)}% applied.")
        return final


class HotelManager:
    def __init__ (self):
        self.guests = []

    def check_in(self, guest):
        self.guests.append(guest)
        print(f"{guest.name}- You have succesfully checked in!")
    
    def check_out(self, guest):
        if guest in self.guests:
            self.guests.remove(guest)
            print(f"{guest.name}- You have successfully checked out!")
        else:
            print(f"{guest.name}- You haven't checked in to check out.")

    def show_current_guests(self):
        if not self.guests:
            print("No current Guests.")
        else:
            print(f"The current guests are:")
            for guest in self.guests:
                guest.display_info()

    def calculate_total_earnings(self):
        total = 0
        for guest in self.guests:
            amount = guest.calculate_charges()
            print(f"{guest.name} will be charged: Rs. {amount:.1f}")
            total += amount
        return total
        
vip = VIPGuest("Alice", 101, 3, 1000, 0.2) 

regular = RegularGuest("Bob", 102, 2, 1000)

hotel = HotelManager()

hotel.check_in(vip)
hotel.check_in(regular)

hotel.show_current_guests()

print("Total Earnings: ")
print(hotel.calculate_total_earnings())

hotel.check_out(regular)

hotel.show_current_guests()