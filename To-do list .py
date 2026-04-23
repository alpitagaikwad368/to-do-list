tasks = []

def show_tasks():
    if len(tasks) == 0:
        print("No tasks found.")
    else:
        print("Your Tasks:")
        for i in range(len(tasks)):
            status = "Done" if tasks[i]["done"] else "Pending"
            print(i + 1, ".", tasks[i]["name"], "-", status)

def add_task():
    name = input("Enter task name: ")
    tasks.append({"name": name, "done": False})
    print("Task added!")

def update_task():
    show_tasks()
    num = int(input("Enter task number to update: "))
    new_name = input("Enter new task name: ")
    tasks[num - 1]["name"] = new_name
    print("Task updated!")

def mark_done():
    show_tasks()
    num = int(input("Enter task number to mark as done: "))
    tasks[num - 1]["done"] = True
    print("Task marked as done!")

def delete_task():
    show_tasks()
    num = int(input("Enter task number to delete: "))
    tasks.pop(num - 1)
    print("Task deleted!")

while True:
    print("To-Do List Menu")
    print("1. Show Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Mark as Done")
    print("5. Delete Task")
    print("6. Exit")

    choice = int(input("Enter choice (1/2/3/4/5/6): "))

    if choice == 1:
        show_tasks()
    elif choice == 2:
        add_task()
    elif choice == 3:
        update_task()
    elif choice == 4:
        mark_done()
    elif choice == 5:
        delete_task()
    elif choice == 6:
        print("Done")
        break
    else:
        print("Invalid choice")