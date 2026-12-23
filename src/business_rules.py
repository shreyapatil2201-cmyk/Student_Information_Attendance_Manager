
from datetime import datetime


# --------------------------------
# 1. CALCULATIONS
# --------------------------------

def attendance_percentage(present_days, total_days):
    if total_days < 0 or present_days < 0:
        raise ValueError("Attendance days cannot be negative.")

    if present_days > total_days:
        raise ValueError("Present days cannot exceed total days.")

    if total_days == 0:
        return 0.0

    return (present_days / total_days) * 100


def average_marks(marks):
    if not marks:
        return 0.0

    if any(mark < 0 or mark > 100 for mark in marks):
        raise ValueError("Marks must be between 0 and 100.")

    return sum(marks) / len(marks)


def marks_percentage(obtained, maximum):
    if maximum <= 0:
        raise ValueError("Maximum marks must be greater than zero.")

    if obtained < 0 or obtained > maximum:
        raise ValueError("Obtained marks must be within the maximum marks.")

    return (obtained / maximum) * 100


def calculate_grade(percentage):
    if percentage < 0 or percentage > 100:
        raise ValueError("Percentage must be between 0 and 100.")

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


# --------------------------------
# 2. BUSINESS RULES
# --------------------------------

class BusinessRules:

    def __init__(self):
        self.students = {}
        self.courses = {}
        self.enrollments = set()
        self.attendance = {}

    # Student management
    def add_student(self, student_id, name):
        if not student_id.strip() or not name.strip():
            raise ValueError("Student ID and name are required.")

        if student_id in self.students:
            raise ValueError("Student ID already exists.")

        self.students[student_id] = name
        return "Student added successfully."

    # Course management
    def add_course(self, course_id, course_name):
        if not course_id.strip() or not course_name.strip():
            raise ValueError("Course ID and name are required.")

        if course_id in self.courses:
            raise ValueError("Course ID already exists.")

        self.courses[course_id] = course_name
        return "Course added successfully."

    # Enrollment management
    def enroll_student(self, student_id, course_id):

        if student_id not in self.students:
            raise ValueError("Student does not exist.")

        if course_id not in self.courses:
            raise ValueError("Course does not exist.")

        enrollment = (student_id, course_id)

        if enrollment in self.enrollments:
            raise ValueError("Student is already enrolled in this course.")

        self.enrollments.add(enrollment)
        return "Student enrolled successfully."

    # Attendance management
    def mark_attendance(self, student_id, course_id, date, status):

        if student_id not in self.students:
            raise ValueError("Student does not exist.")

        if course_id not in self.courses:
            raise ValueError("Course does not exist.")

        if (student_id, course_id) not in self.enrollments:
            raise ValueError("Student is not enrolled in this course.")

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Invalid date. Use YYYY-MM-DD.")

        status = status.strip().capitalize()

        if status not in ("Present", "Absent"):
            raise ValueError("Status must be Present or Absent.")

        key = (student_id, course_id, date)

        if key in self.attendance:
            raise ValueError("Attendance already marked for this date.")

        self.attendance[key] = status
        return "Attendance marked successfully."

    # Calculate attendance from saved records
    def get_attendance_percentage(self, student_id, course_id):

        records = [
            status
            for (sid, cid, date), status in self.attendance.items()
            if sid == student_id and cid == course_id
        ]

        if not records:
            return None

        present = records.count("Present")
        return attendance_percentage(present, len(records))


# --------------------------------
# 3. PERMITTED ACTIONS
# --------------------------------

def display_permitted_actions():

    print("\n========== PERMITTED ACTIONS ==========")

    actions = {
        "Student Management": [
            "Add student",
            "View student",
            "Search student",
            "Update student",
            "Delete student"
        ],
        "Course Management": [
            "Add course",
            "View course",
            "Update course",
            "Delete course"
        ],
        "Enrollment Management": [
            "Enroll student",
            "View enrolled courses"
        ],
        "Attendance Management": [
            "Mark Present or Absent",
            "View attendance",
            "Calculate attendance percentage"
        ],
        "Grade Management": [
            "Enter marks",
            "Update marks",
            "Calculate average marks",
            "Calculate grade"
        ]
    }

    for category, items in actions.items():
        print(f"\n{category}:")
        for item in items:
            print("-", item)


# --------------------------------
# 4. DEMONSTRATION
# --------------------------------

def run_demo():

    print("======================================")
    print(" STUDENT INFORMATION AND ATTENDANCE")
    print("             MANAGER")
    print("======================================")

    display_permitted_actions()

    system = BusinessRules()

    print("\n========== STUDENT MANAGEMENT ==========")

    print(system.add_student("S101", "Rahul"))
    print(system.add_student("S102", "Priya"))

    print("\n========== COURSE MANAGEMENT ==========")

    print(system.add_course("C101", "Python"))
    print(system.add_course("C102", "Java"))

    print("\n========== ENROLLMENT MANAGEMENT ==========")

    print(system.enroll_student("S101", "C101"))

    print("\n========== ATTENDANCE MANAGEMENT ==========")

    print(system.mark_attendance(
        "S101", "C101", "2026-12-20", "Present"
    ))

    print(system.mark_attendance(
        "S101", "C101", "2026-12-21", "Present"
    ))

    print(system.mark_attendance(
        "S101", "C101", "2026-12-22", "Absent"
    ))

    percentage = system.get_attendance_percentage("S101", "C101")

    print(f"Attendance: 2/3 = {percentage:.2f}%")

    print("\n========== GRADE MANAGEMENT ==========")

    marks = [80, 90, 70]

    average = average_marks(marks)
    percentage = marks_percentage(average, 100)
    grade = calculate_grade(percentage)

    print("Marks:", marks)
    print(f"Average Marks: {average:.2f}")
    print(f"Marks Percentage: {percentage:.2f}%")
    print("Grade:", grade)

    print("\n========== EDGE CASE TESTING ==========")

    test_cases = [
        ("Duplicate student", lambda: system.add_student("S101", "Rahul")),
        ("Invalid student enrollment",
         lambda: system.enroll_student("S999", "C101")),
        ("Duplicate enrollment",
         lambda: system.enroll_student("S101", "C101")),
        ("Attendance for unenrolled student",
         lambda: system.mark_attendance("S102", "C101", "2026-12-20", "Present")),
        ("Invalid attendance status",
         lambda: system.mark_attendance("S101", "C101", "2026-12-23", "Late")),
        ("Duplicate attendance",
         lambda: system.mark_attendance("S101", "C101", "2026-12-20", "Present")),
        ("Invalid marks",
         lambda: average_marks([80, 120, 70]))
    ]

    for description, action in test_cases:
        try:
            action()
            print(description + ": Passed")
        except ValueError as error:
            print(description + ": Rejected - " + str(error))

    


if __name__ == "__main__":
    run_demo()
