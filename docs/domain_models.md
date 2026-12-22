
# Domain Models Documentation

## Project
Student Information and Attendance Manager

## 1. Student
Stores the basic information of a student.

Attributes:
- student_id
- name
- course

## 2. Course
Stores information about an available course.

Attributes:
- course_id
- course_name

## 3. Enrollment
Connects a student with a course.

Attributes:
- enrollment_id
- student_id
- course_id

## 4. Attendance
Stores the attendance information of a student.

Attributes:
- attendance_id
- student_id
- date
- status

Allowed attendance statuses:
- Present
- Absent
- Late

## 5. Grade
Stores the marks obtained by a student
in a particular course.

Attributes:
- grade_id
- student_id
- course_id
- marks

Marks must be between 0 and 100.

## Assumptions

1. Every student has a unique student ID.
2. Every course has a unique course ID.
3. Enrollment connects an existing student
   with an existing course.
4. Attendance belongs to a student.
5. Grade belongs to a student and course.
6. Attendance status must be Present,
   Absent or Late.
7. Marks are between 0 and 100.
8. Database-level relationship checks will
   be handled by the repository layer.
