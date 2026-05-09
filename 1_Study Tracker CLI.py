import datetime as dt


class StudySession:
    def __init__ (self, subject, duration, notes):
        self.subject = subject
        self.duration = float(duration)
        self.notes = notes
        self.timestamp = dt.datetime.now()

    def display_info(self):
        start_time = self.timestamp.strftime("%D-%M-%Y %H%M%S")
        print(f"You were studying {self.subject} for {self.duration} minutes starting at {start_time}.")

class StudyTracker:
    def __init__ (self, user_name):
        self.user_name = user_name
        self.sessions = []

    def add_sessions(self, subject, duration, notes):
        session = StudySession(subject, duration, notes)
        self.sessions.append(session)

    def view_sessions(self):
        if not self.sessions:
            print("No data available about the session.")
        else:
            for ses in self.sessions:
                ses.display_info()
    
    def total_study_time(self):
        total = sum(ses.duration for ses in self.sessions)
        print(f"You studied for a total time of {total:.2f} minutes.")
    
    def session_by_subjects(self):
        if not self.sessions:
            print("No session record.")
            return
        session_summary = {}
        for ses in self.sessions:
            session_summary[ses.subject] = session_summary.get[ses.subject, 0] + float(ses.duration)
        for subject, total_time in session_summary.items():
                print(f"{subject}: {total_time:.2f} minutes.")

def study_tracker_CLI():
    user = input("Enter your name: ")
    tracker = StudyTracker(user)
    print(f"\nWelcone {user}. Print type 'help' to view commands.")
    while True:
        cmd = input(">>").strip().lower()
        if cmd == "log":
            try:
                subject = input("Enter subject: ")
                study_duration = float(input("Enter Study Duration (in minutes): "))
                note = input("Enter notes if any: ")
                tracker.add_sessions(subject, study_duration, note)
                print("Session saved.")
            except ValueError:
                print("Invalid subject.")
        elif cmd == "view":
            tracker.view_sessions()
        elif cmd == "total":
            tracker.total_study_time()
        elif cmd == "subjects":
            tracker.session_by_subjects()
        elif cmd == "help":
            print("""
Commands:
                  log-              Add a new study session
                  view-            View all the logged sessions
                  total-           Show the total time spent studying
                  subjects-     Show time spent per subject
                  quit-             Exit program                 
""")
        elif cmd == "quit":
            print("Exiting Study Tracker. Goodbye!!")
            break
        else:
            print("Unknown command. Please type 'help' to view available commands.")
            
study_tracker_CLI()