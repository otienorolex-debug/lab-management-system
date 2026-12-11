from datetime import datetime

from .validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)


tasks = []


def add_task(title, description, due_date):
    if not validate_task_title(title):
        raise ValueError("title must be a non-empty string")
    if not validate_task_description(description):
        raise ValueError("description must be a non-empty string")
    if not validate_due_date(due_date):
        raise ValueError("due_date must be a datetime or use YYYY-MM-DD format")

    if isinstance(due_date, str):
        due_date = datetime.strptime(due_date, "%Y-%m-%d")

    tasks.append(
        {
            "title": title,
            "description": description,
            "due_date": due_date,
            "completed": False,
        }
    )
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):
    if not isinstance(index, int) or not 0 <= index < len(tasks):
        raise IndexError("task index is out of range")
    tasks[index]["completed"] = True
    print("Task marked as complete!")


def view_pending_tasks(tasks=tasks):
    pending_tasks = [task for task in tasks if not task["completed"]]
    if not pending_tasks:
        print("No pending tasks.")
        return

    for task in pending_tasks:
        print(
            f"Title: {task['title']}, "
            f"Description: {task['description']}, "
            f"Due date: {task['due_date']}"
        )


def calculate_progress(tasks=tasks):
    if not tasks:
        return 0
    completed_count = sum(task["completed"] for task in tasks)
    return completed_count / len(tasks) * 100
