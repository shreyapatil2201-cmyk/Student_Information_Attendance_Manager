
from datetime import datetime


def validate_required(value, field_name):
    if value is None or not str(value).strip():
        raise ValueError(f"{field_name} cannot be empty")

    return value.strip() if isinstance(value, str) else value


def validate_id(value, field_name):
    validate_required(value, field_name)

    if isinstance(value, bool):
        raise ValueError(f"{field_name} must be a positive integer")

    try:
        number = int(value)
    except (ValueError, TypeError):
        raise ValueError(f"{field_name} must be a positive integer")

    if str(value).strip() not in (str(number), f"+{number}"):
        raise ValueError(f"{field_name} must be a positive integer")

    if number <= 0:
        raise ValueError(f"{field_name} must be a positive integer")

    return number


def validate_date(value):
    validate_required(value, "Attendance date")

    if not isinstance(value, str):
        raise ValueError("Date must be in YYYY-MM-DD format")

    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format")

    return value


def validate_status(value):
    validate_required(value, "Attendance status")

    if not isinstance(value, str):
        raise ValueError("Status must be Present, Absent or Late")

    value = value.strip().capitalize()

    if value not in ("Present", "Absent", "Late"):
        raise ValueError("Status must be Present, Absent or Late")

    return value


def validate_marks(value):
    if isinstance(value, bool):
        raise ValueError("Marks must be a number between 0 and 100")

    try:
        marks = float(value)
    except (ValueError, TypeError):
        raise ValueError("Marks must be a valid number")

    if not 0 <= marks <= 100:
        raise ValueError("Marks must be between 0 and 100")

    return marks
