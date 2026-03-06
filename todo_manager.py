"""
To-Do List Manager - CLI Application
SyntecxHub Internship Project 3
Features: Add / View / Delete / Mark Done / Tags / Due Dates
Data persisted to tasks.json
"""

import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"



#  FILE I/O FUNCTIONS


def load_tasks():
    """Load tasks from JSON file. Return empty list if file doesn't exist."""
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("⚠️  Warning: Could not read tasks file. Starting fresh.")
        return []


def save_tasks(tasks):
    """Save tasks list to JSON file."""
    try:
        with open(TASKS_FILE, "w") as f:
            json.dump(tasks, f, indent=4)
    except IOError as e:
        print(f"❌ Error saving tasks: {e}")



#  LOGIC FUNCTIONS


def add_task(tasks):
    """Add a new task with optional tag and due date."""
    print("\n─── Add New Task ───")
    title = input("  Task title : ").strip()
    if not title:
        print("  ❌ Task title cannot be empty.")
        return

    tag = input("  Tag (work/personal/study etc.) [optional] : ").strip()
    due = input("  Due date (DD-MM-YYYY) [optional] : ").strip()

    # Validate due date if provided
    if due:
        try:
            datetime.strptime(due, "%d-%m-%Y")
        except ValueError:
            print("  ⚠️  Invalid date format. Due date will not be saved.")
            due = ""

    task = {
        "id": len(tasks) + 1,
        "title": title,
        "tag": tag if tag else "—",
        "due": due if due else "—",
        "done": False,
        "created": datetime.now().strftime("%d-%m-%Y %H:%M")
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"  ✅ Task added successfully! (ID: {task['id']})")


def view_tasks(tasks, filter_done=None):
    """Display tasks. filter_done=None shows all, True=done, False=pending."""
    print("\n─── Task List ───")

    filtered = tasks
    if filter_done is True:
        filtered = [t for t in tasks if t["done"]]
        label = "Completed Tasks"
    elif filter_done is False:
        filtered = [t for t in tasks if not t["done"]]
        label = "Pending Tasks"
    else:
        label = "All Tasks"

    print(f"  📋 {label} ({len(filtered)} found)\n")

    if not filtered:
        print("  No tasks to display.")
        return

    for task in filtered:
        status = "✅" if task["done"] else "⏳"
        print(f"  [{task['id']:>3}] {status}  {task['title']}")
        print(f"         🏷️  Tag: {task['tag']}   📅 Due: {task['due']}   🕐 Created: {task['created']}")
        print()


def mark_done(tasks):
    """Mark a task as completed by ID."""
    view_tasks(tasks, filter_done=False)
    try:
        task_id = int(input("  Enter Task ID to mark as done: ").strip())
    except ValueError:
        print("  ❌ Invalid ID. Please enter a number.")
        return

    for task in tasks:
        if task["id"] == task_id:
            if task["done"]:
                print(f"  ℹ️  Task #{task_id} is already marked as done.")
            else:
                task["done"] = True
                save_tasks(tasks)
                print(f"  ✅ Task #{task_id} marked as done!")
            return
    print(f"  ❌ Task with ID {task_id} not found.")


def delete_task(tasks):
    """Delete a task by ID."""
    view_tasks(tasks)
    try:
        task_id = int(input("  Enter Task ID to delete: ").strip())
    except ValueError:
        print("  ❌ Invalid ID. Please enter a number.")
        return

    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            confirm = input(f"  ⚠️  Delete '{task['title']}'? (y/n): ").strip().lower()
            if confirm == "y":
                tasks.pop(i)
                # Re-number IDs
                for idx, t in enumerate(tasks):
                    t["id"] = idx + 1
                save_tasks(tasks)
                print(f"  🗑️  Task deleted successfully.")
            else:
                print("  Deletion cancelled.")
            return
    print(f"  ❌ Task with ID {task_id} not found.")


def search_by_tag(tasks):
    """Filter and show tasks by tag."""
    tag = input("  Enter tag to search: ").strip().lower()
    print(f"\n─── Tasks tagged '{tag}' ───\n")
    found = [t for t in tasks if t["tag"].lower() == tag]
    if not found:
        print("  No tasks found with that tag.")
        return
    for task in found:
        status = "✅" if task["done"] else "⏳"
        print(f"  [{task['id']:>3}] {status}  {task['title']}   📅 Due: {task['due']}")
    print()


def clear_completed(tasks):
    """Remove all completed tasks."""
    before = len(tasks)
    tasks[:] = [t for t in tasks if not t["done"]]
    # Re-number IDs
    for idx, t in enumerate(tasks):
        t["id"] = idx + 1
    save_tasks(tasks)
    removed = before - len(tasks)
    print(f"  🧹 Removed {removed} completed task(s).")


#  MENU


def print_menu():
    print("\n" + "═" * 40)
    print("   📝  TO-DO LIST MANAGER")
    print("═" * 40)
    print("  1. ➕ Add Task")
    print("  2. 📋 View All Tasks")
    print("  3. ⏳ View Pending Tasks")
    print("  4. ✅ View Completed Tasks")
    print("  5. ✔️  Mark Task as Done")
    print("  6. 🗑️  Delete Task")
    print("  7. 🏷️  Search by Tag")
    print("  8. 🧹 Clear Completed Tasks")
    print("  9. 🚪 Exit")
    print("═" * 40)


def main():
    tasks = load_tasks()
    print("\n  Welcome to To-Do List Manager!")
    print(f"  📂 Loaded {len(tasks)} task(s) from '{TASKS_FILE}'")

    while True:
        print_menu()
        choice = input("  Choose an option (1-9): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            view_tasks(tasks, filter_done=False)
        elif choice == "4":
            view_tasks(tasks, filter_done=True)
        elif choice == "5":
            mark_done(tasks)
        elif choice == "6":
            delete_task(tasks)
        elif choice == "7":
            search_by_tag(tasks)
        elif choice == "8":
            clear_completed(tasks)
        elif choice == "9":
            print("\n  👋 Goodbye! Your tasks have been saved.\n")
            break
        else:
            print("  ❌ Invalid choice. Please enter a number between 1 and 9.")


if __name__ == "__main__":
    main()
