from storage import load_tasks, save_tasks

def complete_task(args):
    tasks = load_tasks()
    task = tasks[int(args[0]) - 1]
    task["done"] = True
    save_tasks(tasks)
    print("Completed:", task["text"])
