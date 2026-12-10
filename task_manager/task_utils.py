
from .validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

# Store tasks in a list
tasks = []


# Add a new task
def add_task(title, description, due_date):

    if not validate_task_title(title):
        return

    if not validate_task_description(description):
        return

    if not validate_due_date(due_date):
        return

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)

    print("Task added successfully!")


# Mark a task as complete
def mark_task_as_complete(title):

    for task in tasks:
        if task["title"].lower() == title.lower():
            task["completed"] = True
            print("Task marked as complete!")
            return

    print("Task not found.")


# View pending tasks
def view_pending_tasks():

    pending_tasks = [
        task for task in tasks
        if not task["completed"]
    ]

    if not pending_tasks:
        print("There are no pending tasks.")
        return

    print("\n--- PENDING TASKS ---")

    for task in pending_tasks:
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print(f"Due Date: {task['due_date']}")


# Calculate progress
def calculate_progress():

    total_tasks = len(tasks)

    if total_tasks == 0:
        print("No tasks available.")
        return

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
