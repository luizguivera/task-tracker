import json
import os
from datetime import datetime
import sys

def data_load():
    if os.path.exists("tasks.json"):
        with open("tasks.json") as file:
            return json.load(file)
    return []

def data_save(tasks):
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)

datetime_format = "%d/%m/%Y %H:%M"

def add_task(description):
    tasks = data_load()

    if tasks:
        maior_id = max(task["id"] for task in tasks) 
    else:
        maior_id = 0

    id = maior_id + 1

    tasks.append({
        "id": id,
        "description": description,
        "status": "todo",
        "createdAt": datetime.now().strftime(datetime_format),
        "updatedAt": datetime.now().strftime(datetime_format)
    })

    data_save(tasks)
    print(f"Task added successfully (ID: {id})")

def find_task_by_id(tasks, id):
    for task in tasks:
        if task["id"] == id:
            return task
        
    return None

def update_task(id, up_description):
    tasks = data_load()

    task = find_task_by_id(tasks, id)

    if not task:
        print(f"Task not found (ID: {id})")
        return
    else:
        task["description"] = up_description
        task["updatedAt"] = datetime.now().strftime(datetime_format)
        data_save(tasks)
        print(f"Task update successfully (ID: {id})")
        return

def delete_task(id):
    tasks = data_load()

    task = find_task_by_id(tasks, id)

    if not task:
        print(f"Task not found (ID: {id})")
        return
    else:
        tasks.remove(task)
        data_save(tasks)
        print(f"Task deleted successfully (ID: {id})")
        return
    
def mark_todo(id):
    tasks = data_load()

    task = find_task_by_id(tasks, id)

    if not task:
        print(f"Task not found (ID: {id})")
        return
    elif task["status"] == "todo":
        print(f"Task ID: {task['id']} is already marked as todo.")
        return
    else:
        task["status"] = "todo"
        task["updatedAt"] = datetime.now().strftime(datetime_format)
        data_save(tasks)
        print(f"Task mark-todo successfuly (ID: {id})")
        return 

def mark_in_progress(id):
    tasks = data_load()

    task = find_task_by_id(tasks, id)

    if not task:
        print(f"Task not found (ID: {id})")
        return
    elif task["status"] == "in-progress":
        print(f"Task ID: {task['id']} is already in progress. Please complete it before marking another task as in-progress.")
        return
    else:
        task["status"] = "in-progress"
        task["updatedAt"] = datetime.now().strftime(datetime_format)
        data_save(tasks)
        print(f"Task mark-in-progress successfuly (ID: {id})")
        return 

def mark_done(id):
    tasks = data_load()

    task = find_task_by_id(tasks, id)

    if not task:
        print(f"Task not found (ID: {id})")
        return
    elif task["status"] == "done":
        print(f"Task ID: {task['id']} is already in done. ")
        return
    else:
        task["status"] = "done"
        task["updatedAt"] = datetime.now().strftime(datetime_format)
        data_save(tasks)
        print(f"Task mark-done successfuly (ID: {id})")
        return

def show_tasks_format(tasks):
    for task in tasks:
        print(f"ID: {task['id']} | Description: {task['description']} | Status: {task['status']} | CreatedAt: {task['createdAt']} | UpdateAt: {task['updatedAt']}")

def show_tasks():
    tasks = data_load()

    if not tasks:
        print("No tasks found.")
        return

    show_tasks_format(tasks)

def filter_tasks_by_status(status):
    tasks = data_load()
    tasks_filtered = [task for task in tasks if task["status"] == status]

    if not tasks_filtered:
        print(f"No tasks found with status '{status}'.")
        return []

    return tasks_filtered

def main():
    # ---- CLI ----
    
    # Validate command line arguments
    if len(sys.argv) < 2:
        print("Usage: python main.py <command> [<args>]")
        sys.exit()

    if len(sys.argv) > 2:
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("ID must be a number")
            sys.exit()

    def print_usage():
        print("Usage: python main.py <command> [<args>]")
        print("Commands:")
        print("  add <description>          Add a new task")
        print("  update <id> <description>  Update an existing task")
        print("  delete <id>                Delete a task")
        print("  mark-in-progress <id>      Mark a task as in-progress")
        print("  mark-done <id>             Mark a task as done")
        print("  list                       List all tasks")
        print("  list-done                  List tasks with status 'done'")
        print("  list-in-progress           List tasks with status 'in-progress'")
        print("  list-todo                  List tasks with status 'todo'")

    command = sys.argv[1]

    if command not in ["help", "add", "update", "delete", "mark-in-progress", "mark-done", "list", "list-done", "list-in-progress", "list-todo"]:
        print(f"Unknown command: {command}")
        print_usage()
        sys.exit()
    elif command == "help":
        print_usage()
    elif command == "add":
        if len(sys.argv) < 3:
            print("Usage: python main.py add <description>")
            sys.exit()
        add_task(sys.argv[2])
    elif command == "update":
        if len(sys.argv) < 4:
            print("Usage: python main.py update <id> <description>")
            sys.exit()
        update_task(task_id, sys.argv[3])
    elif command == "delete":
        if len(sys.argv) < 3:
            print("Usage: python main.py delete <id>")
            sys.exit()
        delete_task(task_id)
    elif command == "mark-in-progress":
        if len(sys.argv) < 3:
            print("Usage: python main.py mark-in-progress <id>")
            sys.exit()
        mark_in_progress(task_id)
    elif command == "mark-done":
        if len(sys.argv) < 3:
            print("Usage: python main.py mark-done <id>")
            sys.exit()
        mark_done(task_id)
    elif command == "list":
        if len(sys.argv) < 2:
            sys.exit()
        show_tasks()
    elif command == "list-done":
        if len(sys.argv) < 2:
            sys.exit()
        show_tasks_format(filter_tasks_by_status("done"))
    elif command == "list-in-progress":
        if len(sys.argv) < 2:
            sys.exit()
        show_tasks_format(filter_tasks_by_status("in-progress"))
    elif command == "list-todo":
        if len(sys.argv) < 2:
            sys.exit()
        show_tasks_format(filter_tasks_by_status("todo"))

if __name__ == "__main__":
    main()