from storage import load_tasks, save_tasks

def delete_task(args):
    tasks = load_tasks()
    task = tasks.pop(int(args[0]) - 1)
    save_tasks(tasks)
    print("Deleted:", task["text"])
