class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self):

        title = input("Enter Title: ").strip()
        description = input("Enter Description: ").strip()

        if not title:
            print("Title cannot be empty!")
            return

        task = {
            "title": title,
            "description": description
        }
        self.tasks.append(task)
        print("Task added successfully!")

    def view_tasks(self):

        if not self.tasks:
            print("No tasks found. Add some tasks first!")
            return

        for index, task in enumerate(self.tasks, start=1):
            print(f"\n[{index}] Title      : {task['title']}")
            print(f"     Description: {task['description']}")

    def delete_task(self):

        if not self.tasks:
            print("No tasks to delete!")
            return

        self.view_tasks()
        print()

        try:
            choice = int(input("Enter task number to delete: "))
            if 1 <= choice <= len(self.tasks):
                removed = self.tasks.pop(choice - 1)
                print(f"Task '{removed['title']}' deleted successfully!")
            else:
                print("Invalid task number. Please try again.")
        except ValueError:
            print("Please enter a valid number.")

    def run(self):
        while True:
            print("\n===== Task Tracker =====")
            print("1. Add Task")
            print("2. View Tasks")
            print("3. Delete Task")
            print("4. Exit")

            choice = input("\nEnter choice: ").strip()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.delete_task()
            elif choice == "4":
                print("Goodbye! Stay productive!")
                break
            else:
                print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    manager = TaskManager()
    manager.run()
