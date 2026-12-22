
"""
models.py

Purpose:
Defines the main domain models for the
Student Information and Attendance Manager.
"""


def validate_required(value, field_name):
    """Check that a required value is not empty."""

    if value is None or not str(value).strip():
        raise ValueError(f"{field_name} cannot be empty")

    return value.strip() if isinstance(value, str) else value


class Student:
    """Stores basic information about a student."""

    def __init__(self, student_id, name, course):

        self.student_id = validate_required(
            student_id, "Student ID"
        )

        self.name = validate_required(
            name, "Student name"
        )

        self.course = validate_required(
            course, "Course"
        )

    def display_student(self):
        """Display student information."""

        print("\n----- STUDENT DETAILS -----")
        print("Student ID:", self.student_id)
        print("Student Name:", self.name)
        print("Course:", self.course)


class Course:
    """Stores information about a course."""

    def __init__(self, course_id, course_name):

        self.course_id = validate_required(
            course_id, "Course ID"
        )

        self.course_name = validate_required(
            course_name, "Course name"
        )


class Enrollment:
    """Connects a student with a course."""

    def __init__(self, enrollment_id, student_id, course_id):

        self.enrollment_id = validate_required(
            enrollment_id, "Enrollment ID"
        )

        self.student_id = validate_required(
            student_id, "Student ID"
        )

        self.course_id = validate_required(
            course_id, "Course ID"
        )


class Attendance:
    """Stores a student's attendance for a date."""

    VALID_STATUSES = ("Present", "Absent", "Late")

    def __init__(self, attendance_id, student_id, date, status):

        self.attendance_id = validate_required(
            attendance_id, "Attendance ID"
        )

        self.student_id = validate_required(
            student_id, "Student ID"
        )

        self.date = validate_required(
            date, "Attendance date"
        )

        self.status = validate_required(
            status, "Attendance status"
        )

        if self.status not in self.VALID_STATUSES:
            raise ValueError(
                "Status must be Present, Absent or Late"
            )


class Grade:
    """Stores a student's marks for a course."""

    def __init__(self, grade_id, student_id, course_id, marks):

        self.grade_id = validate_required(
            grade_id, "Grade ID"
        )

        self.student_id = validate_required(
            student_id, "Student ID"
        )

        self.course_id = validate_required(
            course_id, "Course ID"
        )

        if isinstance(marks, bool):
            raise ValueError("Marks must be a number between 0 and 100")

        try:
            marks = float(marks)
        except (ValueError, TypeError):
            raise ValueError("Marks must be a valid number")

        if not 0 <= marks <= 100:
            raise ValueError("Marks must be between 0 and 100")

        self.marks = marks
