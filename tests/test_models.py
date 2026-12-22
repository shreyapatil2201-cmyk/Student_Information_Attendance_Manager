
import unittest

from src.models import (
    Student,
    Course,
    Enrollment,
    Attendance,
    Grade
)


class TestStudent(unittest.TestCase):

    def test_create_student(self):

        student = Student("S101", "Asha", "Python")

        self.assertEqual(student.student_id, "S101")
        self.assertEqual(student.name, "Asha")
        self.assertEqual(student.course, "Python")

    def test_blank_student_id(self):

        with self.assertRaises(ValueError):
            Student("", "Asha", "Python")

    def test_blank_student_name(self):

        with self.assertRaises(ValueError):
            Student("S101", "", "Python")


class TestCourse(unittest.TestCase):

    def test_create_course(self):

        course = Course("C101", "Python")

        self.assertEqual(course.course_id, "C101")
        self.assertEqual(course.course_name, "Python")

    def test_blank_course_id(self):

        with self.assertRaises(ValueError):
            Course("", "Python")


class TestEnrollment(unittest.TestCase):

    def test_create_enrollment(self):

        enrollment = Enrollment("E101", "S101", "C101")

        self.assertEqual(enrollment.enrollment_id, "E101")
        self.assertEqual(enrollment.student_id, "S101")
        self.assertEqual(enrollment.course_id, "C101")


class TestAttendance(unittest.TestCase):

    def test_create_attendance(self):

        attendance = Attendance(
            "A101", "S101", "2026-12-22", "Present"
        )

        self.assertEqual(attendance.student_id, "S101")
        self.assertEqual(attendance.status, "Present")

    def test_invalid_attendance_status(self):

        with self.assertRaises(ValueError):
            Attendance(
                "A102", "S101", "2026-12-22", "Unknown"
            )


class TestGrade(unittest.TestCase):

    def test_create_grade(self):

        grade = Grade("G101", "S101", "C101", 85)

        self.assertEqual(grade.grade_id, "G101")
        self.assertEqual(grade.marks, 85.0)

    def test_invalid_grade(self):

        with self.assertRaises(ValueError):
            Grade("G102", "S101", "C101", 120)


if __name__ == "__main__":
    unittest.main()
