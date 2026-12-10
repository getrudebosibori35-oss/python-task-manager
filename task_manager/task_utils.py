
from .validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

tasks = []


def add_task(title, description, due_date):
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")
    return task


def mark_task_as_complete(title):
    for task in tasks:
        if task["title"].lower() == title.strip().lower():
            task["completed"] = True
            print("Task marked as complete!")
            return True

    print("Task not found.")
    return False


def view_pending_tasks():
    pending_tasks = [
        task for task in tasks
        if not task["completed"]
    ]

    if len(pending_tasks) == 0:
        print("There are no pending tasks.")
        return pending_tasks

    print("\n--- PENDING TASKS ---")

    for task in pending_tasks:
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print(f"Due Date: {task['due_date']}")

    return pending_tasks


def calculate_progress():
    total_tasks = len(tasks)

    if len(tasks) == 0:
        print("No tasks available.")
        return 0

    completed_tasks = sum(
        1 for task in tasks if task["completed"]
    )

    pending_tasks = total_tasks - completed_tasks

    progress = (completed_tasks / total_tasks) * 100

    print("\n--- TASK PROGRESS ---")
    print(f"Total tasks: {total_tasks}")
    print(f"Completed tasks: {completed_tasks}")
    print(f"Pending tasks: {pending_tasks}")
    print(f"Progress: {progress:.2f}%")

    return progress

