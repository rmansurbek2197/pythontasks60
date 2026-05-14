class Task:
    def __init__(self, name, priority, deadline):
        self.name = name
        self.priority = priority
        self.deadline = deadline

class TaskSorter:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def sort_tasks(self):
        self.tasks.sort(key=lambda x: (x.deadline, x.priority))

    def print_tasks(self):
        for task in self.tasks:
            print(f"Name: {task.name}, Priority: {task.priority}, Deadline: {task.deadline}")

class SmartTaskSorter(TaskSorter):
    def __init__(self):
        super().__init__()

    def sort_tasks(self):
        self.tasks.sort(key=lambda x: (x.deadline, -x.priority))

def main():
    task_sorter = SmartTaskSorter()
    task1 = Task("Buy groceries", 2, "2024-09-17")
    task2 = Task("Do laundry", 1, "2024-09-16")
    task3 = Task("Clean the house", 3, "2024-09-18")
    task_sorter.add_task(task1)
    task_sorter.add_task(task2)
    task_sorter.add_task(task3)
    task_sorter.sort_tasks()
    task_sorter.print_tasks()

def test_task_sorter():
    task_sorter = TaskSorter()
    task1 = Task("Task1", 1, "2024-09-15")
    task2 = Task("Task2", 2, "2024-09-14")
    task3 = Task("Task3", 3, "2024-09-13")
    task_sorter.add_task(task1)
    task_sorter.add_task(task2)
    task_sorter.add_task(task3)
    task_sorter.sort_tasks()
    task_sorter.print_tasks()

def test_smart_task_sorter():
    task_sorter = SmartTaskSorter()
    task1 = Task("Task1", 1, "2024-09-15")
    task2 = Task("Task2", 2, "2024-09-14")
    task3 = Task("Task3", 3, "2024-09-13")
    task_sorter.add_task(task1)
    task_sorter.add_task(task2)
    task_sorter.add_task(task3)
    task_sorter.sort_tasks()
    task_sorter.print_tasks()

if __name__ == "__main__":
    main()
    test_task_sorter()
    test_smart_task_sorter()