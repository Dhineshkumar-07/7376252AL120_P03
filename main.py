
class Task:
    def __init__(self, tid, title, priority, date, status="Pending"):
        self.tid = tid
        self.title = title
        self.priority = priority
        self.date = date
        self.status = status
class TodoManager:
    def __init__(self):
        self.tasks = []
        self.count = 1
        self.load_tasks()
    def load_tasks(self):
        try:
            with open("tasks.txt", "r") as file:
                for line in file:
                    data = line.strip().split("|")
                    if len(data) == 5:
                        task = Task(data[0], data[1], data[2],
                                    data[3], data[4])
                        self.tasks.append(task)
                        number = int(data[0][1:])
                        if number >= self.count:
                            self.count = number + 1
        except FileNotFoundError:
            open("tasks.txt", "w").close()
    def save_tasks(self):
        with open("tasks.txt", "w") as file:
            for task in self.tasks:
                file.write(task.tid + "|" + task.title + "|" +
                           task.priority + "|" + task.date + "|" +
                           task.status + "\n")
    def add_task(self):
        title = input("Enter task: ")
        priority = input("Enter priority (High/Medium/Low): ")
        date = input("Enter due date (DD-MM-YYYY): ")
        task = Task("T" + str(self.count).zfill(3),
                    title, priority, date)
        self.tasks.append(task)
        self.count += 1
        self.save_tasks()
        print("Task added successfully!")
    def display_tasks(self):
        if not self.tasks:
            print("No tasks available!")
            return
        for task in self.tasks:
            print(task.tid,"|", task.title,"|", task.priority,"|",
                  task.date,"|", task.status)
    def complete_task(self):
        tid = input("Enter task ID: ")
        for task in self.tasks:
            if task.tid == tid:
                task.status = "Completed"
                self.save_tasks()
                print("Task completed!")
                return
        print("Task not found!")
    def delete_task(self):
        tid = input("Enter task ID: ")
        for task in self.tasks:
            if task.tid == tid:
                self.tasks.remove(task)
                self.save_tasks()
                print("Task deleted!")
                return
        print("Task not found!")
    def summary(self):
        completed = 0
        pending = 0
        for task in self.tasks:
            if task.status == "Completed":
                completed += 1
            else:
                pending += 1
        print("Total tasks:", len(self.tasks))
        print("Completed:", completed)
        print("Pending:", pending)
    def menu(self):
        while True:
            print("\n--- TO-DO LIST MANAGER ---")
            print("1. Add Task")
            print("2. Display Tasks")
            print("3. Complete Task")
            print("4. Delete Task")
            print("5. Summary")
            print("0. Exit")
            choice = input("Enter choice: ")
            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.display_tasks()
            elif choice == "3":
                self.complete_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.summary()
            elif choice == "0":
                print("Thank you!")
                break
            else:
                print("Invalid choice!")
obj = TodoManager()
obj.menu()
