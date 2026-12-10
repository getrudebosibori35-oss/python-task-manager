
from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str):
        print("Error: Task title must be text.")
        return False

    if not title.strip():
        print("Error: Task title cannot be empty.")
        return False

    return True


def validate_task_description(description):
    if not isinstance(description, str):
        print("Error: Description must be text.")
        return False

    if not description.strip():
        print("Error: Description cannot be empty.")
        return False

    return True


def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True

    except (ValueError, TypeError):
        print("Error: Invalid date. Use YYYY-MM-DD.")
        return False
