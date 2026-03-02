import json
import os

FILE_NAME = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file)


def add_task(tasks):
    title = input("Enter task: ")
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print("Task added!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    for index, task in enumerate(tasks):
        status = "✔" if task["done"] else "✘"
        print(f"{index + 1}. {task['title']} [{status}]")


def mark_done(tasks):
    view_tasks(tasks)
    choice = int(input("Task number to mark complete: ")) - 1
    tasks[choice]["done"] = True
    save_tasks(tasks)
    print("Task updated!")


def delete_task(tasks):
    view_tasks(tasks)
    choice = int(input("Task number to delete: ")) - 1
    tasks.pop(choice)
    save_tasks(tasks)
    print("Task deleted!")


def main():
    tasks = load_tasks()

    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Complete")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()