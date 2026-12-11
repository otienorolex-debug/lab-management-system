from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str) or len(title.strip()) == 0:
        raise ValueError("title must be a non-empty string")
    return True


def validate_task_description(description):
    if not isinstance(description, str) or len(description.strip()) == 0:
        raise ValueError("description must be a non-empty string")
    return True


def validate_due_date(due_date):
    if isinstance(due_date, datetime):
        return True
    if not isinstance(due_date, str):
        raise ValueError("due_date must use YYYY-MM-DD format")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError as error:
        raise ValueError("due_date must use YYYY-MM-DD format") from error
    return True
