class Task:
    def __init__ (self, name, description, priority, status):
        self.name = name
        self.description = description
        self.priority = priority
        self.status = status

    def display_info(self):
        print(f"The Task {self.name} is a {self.description} task.")

    def edit_task(self, new_priority, new_status):
        self.priority = new_priority
        self.status = new_status
        print(f"Task {self.name} has been modified.")
    
    def task_completion(self):
        print(f"Congratulation on completing task {self.name}. Now take a break for some time to relax.")
        
    def task_pending(self):
        print(f"Your task {self.name} is pending. Complete it before the end of today. Hurry Up! We don't have much time left.")\
        

class TaskManager:
    def __init__ (self):
        self.tasks_list = []
        self.completed_task = []
        self.pending_tasks = []

    def add_task(self, name, descritpion, priority, status):
        task = Task(name, descritpion, priority, status)
        self.tasks_list.append(task)
        if status == "complete":
            self.completed_task.append(task)
        elif status == "pending":
            self.pending_tasks.append(task)

    def view_task(self):
        if not self.tasks_list:
            print("No Tasks available.")
        else:
            for task in self.tasks_list:
                task.display_info()
    
    def edit_task(self, task_name, set_new_priority, set_new_status):
        for task in self.tasks_list:
            if task.name == task_name:
                if task in self.completed_task:
                    self.completed_task.remove(task)
                elif task in self.pending_tasks:
                    self.pending_tasks.remove(task)
                task.edit_task(set_new_priority, set_new_status)
                if set_new_status == "complete":
                    self.completed_task.append(task)
                elif set_new_status == "pending":
                    self.pending_tasks.append(task)
                return
        print(f"Task '{task_name}' not found.")
    
    def remove_task(self, name):
        for task in self.tasks_list:
            if task.name == name:
                self.tasks_list.remove(task)
                print(f"Task {name} removed.")
                return
        print(f"Task {name} does not exist to be removed.")
            
    def filter_task(self, status):
        if status == "complete":
            filtered = [task for task in self.tasks_list if task.status == "complete" ]
            if not filtered:
                print("No tasks completed yet.")
            else:
                for task in filtered:
                    task.task_completion()
        elif status == "pending":
            filtered = [task for task in self.tasks_list if task.status == "pending"]
            if not filtered:
                print("All tasks are complete. Welldone!")
            else:
                for task in filtered:
                    task.task_pending()
        else:
            print("Invalid status entered. Use 'complete' or 'pennding'.")


def menu():
    name = input("Enter your name: ")
    print(f"Hello {name}! Welcome to Task Manager.")
    print("Please type 'help' to view available commands.")

    manager = TaskManager()

    while True:
        cmd = input(">>").strip().lower()
        if cmd == "add":
            task_name = input("Enter tha task name: ")
            task_description = input("Enter Task description: ")
            task_priority = input("Enter Task priority: ")
            task_status = input("Enter Task Status ('complete' for the completed tasks\n 'pending' for the tasks pending): ")
            manager.add_task(task_name, task_description, task_priority, task_status)
            print("Task details Saved.")
        elif cmd == "remove":
            n = input("Enter task name to be removed: ")
            manager.remove_task(n)
        elif cmd == "edit":
            n_name = input("Enter Task name: ")
            n_priority = input("Give us the new priority: ")
            n_status = input("Give the new status ('complete' or 'pending'): ").strip().lower()
            manager.edit_task(n_name, n_priority, n_status)
            print("New Details Saved.")
        elif cmd == "view":
            print("Viewing your task(s) details.")
            manager.view_task()
        elif cmd == "filter":
            print("'complete' for completed tasks, 'pending' for pending tasks.")
            fil = input("Enter the current status of the task you want to filter: ").strip().lower()
            manager.filter_task(fil)
        elif cmd == "help":
            print("""
Commands:
                  add             -  adds a new task
                  remove       -  removes an existing task
                  edit            -  edits an existing task
                  view            - to see details
                  filter          -  to filter tasks
                  quit            -  to quit the program
                  help           - to view this window
""")
        elif cmd == "quit":
            print(f"Thank you ({name}) for using Task Manager.Goodbye!")
            print("Looking forward to see you again.")
            break
        else:
            print("Invalid instructions. Please type 'help' to view available commands.")

menu()