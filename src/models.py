class Student:

    def __init__(self, student_id, name, course):

        if not student_id.strip():
            raise ValueError("Student ID cannot be empty")

        if not name.strip():
            raise ValueError("Student name cannot be empty")

        if not course.strip():
            raise ValueError("Course cannot be empty")

        self.student_id = student_id
        self.name = name
        self.course = course

    def display_student(self):

        print("\n----- STUDENT DETAILS -----")
        print("Student ID:", self.student_id)
        print("Student Name:", self.name)
        print("Course:", self.course)
