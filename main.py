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
    
def add_task(description):
    tasks = data_load()

    id = len(tasks) + 1

    tasks.append({
        "id": id,
        "description": description,
        "status": "todo",
        "createdAt": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "updatedAt": datetime.now().strftime("%d/%m/%Y %H:%M")
    })

    data_save(tasks)
    print(f"Task added successfully (ID: {id})")

def update_task(id, up_description):
    id = id -1

    tasks = data_load()

    
    for task in tasks: # Verifica se a task existe
        if task["id"] == id + 1:
            task["description"] = up_description
            task["updatedAt"] = datetime.now().strftime("%d/%m/%Y %H:%M")
            break
        else:
            print(f"Task not found (ID: {id + 1})")
            return

    data_save(tasks)
    print(f"Task update successfully (ID: {id + 1})")

def delete_task(id):
    id = id -1

    tasks = data_load()

    for task in tasks: # Verifica se a task existe
        if task["id"] == id + 1:
            tasks.pop(id)
            break
        else:
            print(f"Task not found (ID: {id + 1})")
            return

    data_save(tasks)
    print(f"Task deleted successfully (ID: {id + 1})")

def mark_in_progress(id):
    id = id - 1

    tasks = data_load()

    for task in tasks: # Verifica se ja estar em progresso
        if task["id"] == id + 1 and task["status"] == "in-progress":
            print(f"Task ID: {task['id']} is already in progress. Please complete it before marking another task as in-progress.")
            return
    
    for task in tasks: # Verifica se a task existe
        if task["id"] == id + 1:
            task["status"] = "in-progress"
            break
        else:
            print(f"Task not found (ID: {id + 1})")
            return

    data_save(tasks)
    print(f"Task mark-in-progress successfuly (ID: {id + 1})")

def mark_done(id):
    id = id - 1

    tasks = data_load()

    for task in tasks:
        if task["id"] == id + 1 and task["status"] == "done":
            print(f"Task ID: {task['id']} is already in done. ")
            return
    
    for task in tasks:
        if task["id"] == id + 1:
            task["status"] = "done"
            break
        else:
            print(f"Task not found (ID: {id + 1})")
            return
    
    data_save(tasks)
    print(f"Task mark-done successfuly (ID: {id + 1})")

def show_list():
    tasks = data_load()

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        print(f"ID: {task['id']} | Description: {task['description']} | Status: {task['status']} | CreatedAt: {task['createdAt']} | UpdateAt: {task['updatedAt']}")

# ---- CLI ----
    
if len(sys.argv) < 2:
    print("Comando invalido!")
    sys.exit()

command = sys.argv[1]

if command == "add":
    if len(sys.argv) < 3:
        print("Falta descricao!")
        sys.exit()
    add_task(sys.argv[2])

if command == "update":
    if len(sys.argv) < 4:
        print("Falta ID ou descricao!")
        sys.exit()
    update_task(int(sys.argv[2]), sys.argv[3])

if command == "delete":
    if len(sys.argv) < 3:
        print("Falta ID!")
        sys.exit()
    delete_task(int(sys.argv[2]))

if command == "mark-in-progress":
    if len(sys.argv) < 3:
        print("Falta ID!")
        sys.exit()
    mark_in_progress(int(sys.argv[2]))

if command == "mark-done":
    if len(sys.argv) < 3:
        print("Falta ID!")
        sys.exit()
    mark_done(int(sys.argv[2]))

if command == "list":
    if len(sys.argv) < 2:
        sys.exit()
    show_list()