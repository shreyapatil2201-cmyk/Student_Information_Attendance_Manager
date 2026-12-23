
# Data Dictionary

## 1. Student

| Field | Data Type | Description | Constraint |
|---|---|---|---|
| student_id | String | Unique student ID | Required, Unique |
| name | String | Student name | Required |
| course | String | Student course | Required |

## 2. Course

| Field | Data Type | Description | Constraint |
|---|---|---|---|
| course_id | String | Unique course ID | Required, Unique |
| course_name | String | Course name | Required |

## 3. Enrollment

| Field | Data Type | Description | Constraint |
|---|---|---|---|
| enrollment_id | String | Unique enrollment ID | Required, Unique |
| student_id | String | Student reference | Foreign Key |
| course_id | String | Course reference | Foreign Key |

## 4. Attendance

| Field | Data Type | Description | Constraint |
|---|---|---|---|
| attendance_id | String | Unique attendance ID | Required, Unique |
| student_id | String | Student reference | Foreign Key |
| course_id | String | Course reference | Foreign Key |
| attendance_date | Date | Attendance date | Valid Date |
| status | String | Attendance status | Required |

## 5. Grade

| Field | Data Type | Description | Constraint |
|---|---|---|---|
| grade_id | String | Unique grade ID | Required, Unique |
| student_id | String | Student reference | Foreign Key |
| course_id | String | Course reference | Foreign Key |
| marks | Float | Student marks | 0 to 100 |


# Input Formats

| Field | Format | Example |
|---|---|---|
| Student ID | S followed by digits | S101 |
| Student Name | Text | Asha |
| Course | Text | Python |
| Course ID | Agreed course ID | C101 |
| Enrollment ID | Agreed enrollment ID | E101 |
| Attendance ID | Agreed attendance ID | A101 |
| Attendance Date | YYYY-MM-DD | 2026-01-05 |
| Attendance Status | Present / Absent | Present |
| Grade ID | Agreed grade ID | G101 |
| Marks | Number between 0 and 100 | 80 |


# Validation Rules

## Student
1. Student ID cannot be empty.
2. Student ID must be unique.
3. Student ID must follow the agreed format.
4. Student name cannot be empty.
5. Course cannot be empty.

## Course
1. Course ID cannot be empty.
2. Course ID must be unique.
3. Course name cannot be empty.

## Enrollment
1. Enrollment ID must be unique.
2. Student ID must exist.
3. Course ID must exist.
4. Duplicate enrollment must not be allowed.

## Attendance
1. Attendance ID must be unique.
2. Student ID must exist.
3. Course ID must exist.
4. Attendance date must be valid.
5. Date format must be YYYY-MM-DD.
6. Status must be Present or Absent.
7. Student must be enrolled in the course.
8. Duplicate attendance for the same student and course on the same date must not be allowed.

## Grade
1. Grade ID must be unique.
2. Student ID must exist.
3. Course ID must exist.
4. Marks must be numeric.
5. Marks must be between 0 and 100.
