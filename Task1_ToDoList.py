class Task:
    def __init__(self, description):
        self.description = description
        self.completed = False

    def mark_completed(self):
        self.completed = True


class ToDoList:
    def __init__(self):
        self.tasks = {}

    def add_task(self, description):
        task_id = len(self.tasks) + 1
        self.tasks[task_id] = Task(description)

    def complete_task(self, task_id):
        if task_id in self.tasks:
            self.tasks[task_id].mark_completed()
        else:
            print("Task not found.")

    def view_tasks(self):
        for task_id, task in self.tasks.items():
            status = "Completed" if task.completed else "Pending"
            print(f"{task_id}. {task.description} - {status}")


todo = ToDoList()
todo.add_task("Learn Python Basics")
todo.add_task("Complete Internship Tasks")
todo.complete_task(1)
todo.view_tasks()
