import datetime as dt


class Habit:
    def __init__ (self, name, habit_type, weekly_goal):
        self.name = name
        self.habit_type = habit_type
        self.completion_dates = []
        self.streak = 0
        self.weekly_goal = int(weekly_goal)
    
    def mark_completed(self):
        today = dt.date.today()
        if today not in self.completion_dates:
            self.completion_dates.append(today)
            self.streak += 1
            time  = dt.datetime.now().strftime("%d-%m-%Y %H:%M%S")
            print(f"Congrats on completing '{self.name}' today at time {time}.")
        else: 
            print(f"You have already marked '{self.name}' completed today.")

    def get_current_streak(self):
        print(f"Current streak for '{self.name}': {self.streak} days")
        return self.streak
    
    def weekly_progress(self):
        this_week = dt.date.today(). isocalendar()[1]
        count = sum( 1 for d in self.completion_dates if d.isocalendar()[1] == this_week)
        print(f"Habit '{self.name}' completed {count} times this week.")
        if count < self.weekly_goal:
            print(f"Below weekly goal! Weekly goal is {self.weekly_goal} times.")
        return count

    def display_info(self):
        print(f"{self.habit_type.capitalize()} Habit: '{self.name}' | Weekly Goal: {self.weekly_goal} times.")


class HabitTracker:
    def __init__ (self, username):
        self.username = username
        self.habits = []

    def add_habit(self, name, habit_type, weekly_goal):
        habit = Habit(name, habit_type, weekly_goal)
        self.habits.append(habit)
        print(f"Habit '{name}' added successfully.")

    def remove_habits(self, name):
        for habit in self.habits:
            if habit.name == name:
                self.habits.remove(habit)
                print(f"Habit '{name}' removed.")
                return
            print("Habit not found.")

    def mark_habit_completed(self, name):
        for habit in self.habits:
            if habit.name == name:
                habit.mark_completed()
                return
        print("Habit not found.")
        
    def show_habits(self):
        if not self.habits:
            print("No Habits to show.")
            return
        for habit in self.habits:
            habit.display_info()
            habit.weekly_progress()
        
    def get_habit_by_name(self, name):
        for habit in self.habits:
            if habit.name == name:
                habit.display_info()
                habit.weekly_progress()
                return
        print("Habit not found.")

def menu():
    name = input("Enter your name: ")
    print(f"\n Welcome {name}! Please type 'help' to view available commands.")
    tracker = HabitTracker(name)
    while True:
        cmd = input (">>").strip().lower()
        if cmd == "add":
            print("Add Habits.")
            hab_name = input("Enter habit name: ")
            hab_type = input("Enter habit type '(daily, weekly, etc.)': ").strip().lower()
            if hab_type == "weekly":
                goal = input("Weekly Goal: ")
                tracker.add_habit(hab_name, hab_type, goal)
                print("Information saved.")
            else:
                print("Only weekly habits are supported for now.")
        elif cmd == "view":
            hab_name= input("Enter habit name to view details: ")
            tracker.get_habit_by_name(hab_name)

        elif cmd == "done":
            hab_name= input("Enter habit name to mark as completed: ")
            tracker.mark_habit_completed(hab_name)

        elif cmd == "streak":
            hab_name= input("Enter habit name to view streak: ")
            for h in tracker.habits:
                if h.name == hab_name:
                    hab_name.get_current_streak()
                    break
                else:
                    print("Habit not found.")
        elif cmd == "progress":
            hab_name= input("Enter habit name to check weekly progress: ")
            for h in tracker.habits:
                if h.name == hab_name:
                    h.weekly_progress()
        elif cmd == "remove":
            hab_name = input("Enter habit to remove: ")
            tracker.remove_habits(hab_name)
        elif cmd == "help":
            print("""
Commads:
                  view-                 Habit Information
                  remove-               Remove Habit
                  add-                  Add Habits
                  streak-               Check Streak
                  progress-             Check Progress
                  done-                 To mark habit as completed
                  quit-                Quit Program
""")
        elif cmd == "quit":
            print("Goodbye!")
            break
        else:
            print("Invalid command. Type 'help' to view available commands.")

menu()