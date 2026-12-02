import json
from pathlib import Path
from datetime import datetime

DATA_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        print("Task data is invalid. Starting with an empty task list.")
        return []


def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks found.")
        return
    print("\n--- Your Tasks ---")
    for task in tasks:
        status = "✓" if task["completed"] else " "
        print(f'{task["id"]}. [{status}] {task["title"]}  (added: {task["created"]})')


def add_task(tasks):
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return
    next_id = max((task["id"] for task in tasks), default=0) + 1
    tasks.append({
        "id": next_id,
        "title": title,
        "completed": False,
        "created": datetime.now().strftime("%Y-%m-%d")
    })
    save_tasks(tasks)
    print("Task added successfully.")


def complete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    try:
        task_id = int(input("Enter task ID to mark complete: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    for task in tasks:
        if task["id"] == task_id:
            if task["completed"]:
                print("That task is already completed.")
            else:
                task["completed"] = True
                save_tasks(tasks)
                print("Task marked as completed.")
            return
    print("Task ID not found.")


def delete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    updated = [task for task in tasks if task["id"] != task_id]
    if len(updated) == len(tasks):
        print("Task ID not found.")
        return
    save_tasks(updated)
    print("Task deleted.")


def main():
    tasks = load_tasks()
    while True:
        print("\n=== Student Task Tracker ===")
        print("1. View tasks")
        print("2. Add task")
        print("3. Mark task complete")
        print("4. Delete task")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
            tasks = load_tasks()
        elif choice == "3":
            complete_task(tasks)
            tasks = load_tasks()
        elif choice == "4":
            delete_task(tasks)
            tasks = load_tasks()
        elif choice == "5":
            print("Good luck with your studies!")
            break
        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
