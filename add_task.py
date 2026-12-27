from storage import load_tasks, save_tasks

def add_task(args):
    text = " ".join(args)
    tasks = load_tasks()
    tasks.append({"text": text, "done": False})
    save_tasks(tasks)
    print("Added:", text)
