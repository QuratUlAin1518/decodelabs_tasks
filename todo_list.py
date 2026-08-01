"""
DecodeLabs - Python Programming Industrial Training Kit
Project 1: The To-Do List
---------------------------------------------------------
Goal:
    Build a program where users can add tasks (e.g., "Finish
    Python assignment") to a list and view them.

Key Skill:
    Lists (append & print loops).

Architecture (as taught in the kit):
    - STORAGE : my_tasks list holds the data in memory (RAM).
    - PROCESS : add_task() modifies the data.
    - DISPLAY : view_tasks() reads/prints the data using enumerate().
    - PERSISTENCE: save_tasks()/load_tasks() move data between
      volatile memory (RAM) and permanent storage (a JSON file),
      so tasks aren't lost when the program closes.
    - MODEL/VIEW split: the data-logic functions (model) are kept
      separate from the menu/input loop (view), matching the
      "Decoupling the Architecture" slide.
"""

import json
import os

DATA_FILE = "tasks.json"


# ---------------------- MODEL (Data Logic) ----------------------

def load_tasks():
    """Load tasks from disk into memory. Returns an empty list
    if no save file exists yet (the Storage tank starts empty)."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []


def save_tasks(my_tasks):
    """Persist the in-memory list to disk (RAM -> Disk)."""
    with open(DATA_FILE, "w") as f:
        json.dump(my_tasks, f, indent=2)


def add_task(my_tasks, task_name):
    """PROCESS step: append a new task to the list. O(1) amortized."""
    my_tasks.append(task_name)


# ---------------------- VIEW (User Interface) ----------------------

def view_tasks(my_tasks):
    """DISPLAY step: iterate and print every task with its index,
    using enumerate() for the 'professional' way (Index + Value)."""
    if not my_tasks:
        print("\n📭 Your to-do list is empty. Add a task to get started!\n")
        return

    print("\n📋 YOUR TO-DO LIST")
    print("-" * 30)
    for index, task in enumerate(my_tasks, start=1):
        print(f"{index}. {task}")
    print("-" * 30 + "\n")


def print_menu():
    print("=" * 30)
    print("   DECODELABS TO-DO LIST")
    print("=" * 30)
    print("1. Add a task")
    print("2. View tasks")
    print("3. Remove a task")
    print("4. Exit")


# ---------------------- CONTROLLER (main loop) ----------------------

def main():
    my_tasks = load_tasks()  # Storage: start from whatever was saved

    while True:
        print_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            task_name = input("Enter the new task: ").strip()
            if task_name:
                add_task(my_tasks, task_name)
                save_tasks(my_tasks)
                print(f"✅ Added: '{task_name}'\n")
            else:
                print("⚠️  Task cannot be empty.\n")

        elif choice == "2":
            view_tasks(my_tasks)

        elif choice == "3":
            view_tasks(my_tasks)
            if my_tasks:
                try:
                    num = int(input("Enter task number to remove: "))
                    if 1 <= num <= len(my_tasks):
                        removed = my_tasks.pop(num - 1)
                        save_tasks(my_tasks)
                        print(f"🗑️  Removed: '{removed}'\n")
                    else:
                        print("⚠️  Invalid task number.\n")
                except ValueError:
                    print("⚠️  Please enter a valid number.\n")

        elif choice == "4":
            print("👋 Goodbye! Your tasks have been saved.")
            break

        else:
            print("⚠️  Invalid option, please choose 1-4.\n")


if __name__ == "__main__":
    main()
