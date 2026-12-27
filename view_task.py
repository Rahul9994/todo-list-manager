from storage import load_tasks

def view_tasks(args):
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet")
    for number, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"{number}. [{mark}] {task['text']}")
