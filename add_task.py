from storage import load_tasks, save_tasks

def add_task(args):
    text = " ".join(args)
    if not text:
        print("Task text is empty")
        return
    tasks = load_tasks()
    tasks.append({"text": text, "done": False})
    save_tasks(tasks)
    print("Added:", text)
