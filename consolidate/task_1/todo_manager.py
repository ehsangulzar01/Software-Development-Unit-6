"""Unit 6 Consolidate - Task 1: Modular To-Do List Manager using Python functions."""

from typing import TypedDict


class Task(TypedDict):
    """Represents a single to-do item."""

    title: str
    completed: bool


def get_non_empty_text(prompt: str) -> str:
    """Prompt until the user provides non-empty text."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Task title cannot be empty. Please try again.")


def get_task_number(prompt: str, total_tasks: int) -> int:
    """Prompt for a valid 1-based task number within [1, total_tasks]."""
    while True:
        raw_value = input(prompt).strip()
        try:
            task_number = int(raw_value)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if not (1 <= task_number <= total_tasks):
            print(f"Please enter a number between 1 and {total_tasks}.")
            continue

        return task_number


def add_task(tasks: list[Task], title: str) -> Task:
    """Create a new pending task and append it to the task list."""
    new_task: Task = {"title": title, "completed": False}
    tasks.append(new_task)
    return new_task


def mark_task_completed(tasks: list[Task], task_number: int) -> bool:
    """Mark the selected task as completed; return False if already completed."""
    task = tasks[task_number - 1]
    if task["completed"]:
        return False
    task["completed"] = True
    return True


def remove_task(tasks: list[Task], task_number: int) -> Task:
    """Remove and return the task at the given 1-based position."""
    return tasks.pop(task_number - 1)


def display_tasks(tasks: list[Task]) -> None:
    """Display all tasks with completion checkboxes and summary counts."""
    print("\n=== To-Do List ===")
    if not tasks:
        print("No tasks yet. Add one from the menu!")
        return

    for index, task in enumerate(tasks, start=1):
        status_mark = "x" if task["completed"] else " "
        print(f"{index}. [{status_mark}] {task['title']}")

    completed_count = sum(1 for task in tasks if task["completed"])
    print(f"Progress: {completed_count}/{len(tasks)} completed")


def handle_add_task(tasks: list[Task]) -> None:
    """Prompt for a task title and add it to the list."""
    title = get_non_empty_text("Enter task description: ")
    added = add_task(tasks, title)
    print(f"Added task: '{added['title']}'")


def handle_complete_task(tasks: list[Task]) -> None:
    """Display tasks and mark a chosen task as completed."""
    if not tasks:
        print("No tasks available to complete.")
        return

    display_tasks(tasks)
    task_number = get_task_number("Enter task number to mark completed: ", len(tasks))
    if mark_task_completed(tasks, task_number):
        print(f"Marked '{tasks[task_number - 1]['title']}' as completed.")
    else:
        print(f"Task '{tasks[task_number - 1]['title']}' is already completed.")


def handle_remove_task(tasks: list[Task]) -> None:
    """Display tasks and remove a chosen task from the list."""
    if not tasks:
        print("No tasks available to remove.")
        return

    display_tasks(tasks)
    task_number = get_task_number("Enter task number to remove: ", len(tasks))
    removed = remove_task(tasks, task_number)
    print(f"Removed task: '{removed['title']}'")


def main() -> None:
    """Run the interactive modular to-do list manager."""
    tasks: list[Task] = []
    print("=== Modular To-Do List Manager ===")

    while True:
        print("\nMenu:")
        print("1. Add task")
        print("2. Mark task as completed")
        print("3. Display tasks")
        print("4. Remove task")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            handle_add_task(tasks)
        elif choice == "2":
            handle_complete_task(tasks)
        elif choice == "3":
            display_tasks(tasks)
        elif choice == "4":
            handle_remove_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select an option from 1 to 5.")


if __name__ == "__main__":
    main()
