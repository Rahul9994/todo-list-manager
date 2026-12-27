import sys
from view_task import view_tasks

# each feature adds its import above and its command below
commands = {
    "view": view_tasks,
}

if len(sys.argv) > 1 and sys.argv[1] in commands:
    commands[sys.argv[1]](sys.argv[2:])
else:
    print("Usage: python todo.py <command>")
    print("Commands:", ", ".join(commands) or "none yet")
