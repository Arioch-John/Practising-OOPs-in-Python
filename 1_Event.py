class Event:
    def __init__ (self, client_name, event_date, guest_count, base_cost_per_guest):
        self.client_name = client_name
        self.event_date = event_date
        self.guest_count = guest_count
        self.base_cost_per_guest = base_cost_per_guest

    def calculate_total_cost(self):
        return self.guest_count * self.base_cost_per_guest
    
    def display_event_details(self):
        print(f"{self.client_name} has booked an event on {self.event_date}. Total Guests: {self.guest_count}")


class Wedding(Event):

    def calculate_total_cost(self):
        print("For Wedding events we charge a flat rate of $2000 for the Decoration.")
        amount = self.guest_count * self.base_cost_per_guest + 2000
        print(f"Total Cost: {amount}")
        return amount


class CorporateEvent(Event):

    def calculate_total_cost(self):
        print("For Corporate Events if the guests are above 100 you get a '10%' discount.")
        amount = self.guest_count * self.base_cost_per_guest
        if self.guest_count > 100:
            amount *= 0.9
            print(f"Total Cost: {amount}")
            return amount
        else: 
            print("Your guests are less than 100 so there are no discounts for you")
            print(f"Your total cost: {amount}")
            return amount


class BirthdayParty(Event):

    def calculate_total_cost(self):
        print("For Birthday Parties a fixed amount of $300 is charged.")
        amount = self.guest_count * self.base_cost_per_guest + 300
        print(f"Total Cost: {amount}")
        return amount


class EventManager:
    def __init__ (self):
        self.events = []

    def schedule_event(self, event):
        self.events.append(event)

    def show_all_events(self):
        print("All the currently listed events are: ")
        for event in self.events:
            event.display_event_details()

    def calculate_total_revenue(self):
        total = 0
        for event in self.events:
            total += event.calculate_total_cost()
        return total

wedding = Wedding("Alice & John", "2025-08-20", 150, 100)

corporate = CorporateEvent("Tech Corp", "2025-09-10", 120, 80)

birthday = BirthdayParty("Tommy", "2025-06-05", 30, 50)

manager = EventManager()

manager.schedule_event(wedding)
manager.schedule_event(corporate)
manager.schedule_event(birthday)

manager.show_all_events()

print(f"Total Revenue: {manager.calculate_total_revenue()}")