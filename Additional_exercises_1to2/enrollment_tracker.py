# ==================================================
# Additional Exercise 1: Course Enrollment Tracker

import sqlite3

conn = sqlite3.connect("enrollment_tracker.db")
cursor = conn.cursor()

# --------------------------
# Create Tables

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_code TEXT UNIQUE NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS enrollments (
    student_id INTEGER,
    course_id INTEGER,

    UNIQUE(student_id, course_id),

    FOREIGN KEY(student_id)
        REFERENCES students(id),

    FOREIGN KEY(course_id)
        REFERENCES courses(id)
)
""")

conn.commit()

# --------------------------
# Course Data (5+)

courses = [
    ("BS ECE",),
    ("BS EE",),
    ("BS CE",),
    ("BS COE",),
    ("BS ME",)
]

cursor.executemany(
    """
    INSERT OR IGNORE INTO courses
    (course_code)
    VALUES (?)
    """,
    courses
)

# --------------------------
# Student Data (10+)

students = [
    ("Anna Lynn",),
    ("Gav Santos",),
    ("Ayden Bautista",),
    ("John Lloyd Cruz",),
    ("Maria Teresa",),
    ("Joshua Garcia",),
    ("Flora Flores",),
    ("Paul Magalona",),
    ("Kevin Durant",),
    ("LeBron James",)
]

cursor.executemany(
    """
    INSERT OR IGNORE INTO students
    (full_name)
    VALUES (?)
    """,
    students
)

conn.commit()

# --------------------------
# Minimum 15 enrollments


enrollment_data = [
    (1, 1), (1, 2),
    (2, 3), (2, 1),
    (3, 1), (3, 4),
    (4, 2),
    (5, 3), (5, 4),
    (6, 5),
    (7, 1), (7, 2),
    (8, 5),
    (9, 4),
    (10, 3),
    (10, 1)
]

for record in enrollment_data:

    try:

        cursor.execute(
            """
            INSERT INTO enrollments
            VALUES (?,?)
            """,
            record
        )

    except sqlite3.IntegrityError:

        print(
            "Duplicate enrollment prevented:",
            record
        )

conn.commit()

# --------------------------
# Courses of a Student


student_name = "Ayden Bautista"

cursor.execute(
    """
    SELECT c.course_code
    FROM enrollments e

    JOIN students s
    ON e.student_id = s.id

    JOIN courses c
    ON e.course_id = c.id

    WHERE s.full_name = ?
    """,
    (student_name,)
)

print("\nCOURSES OF STUDENT")
print(student_name)

for row in cursor.fetchall():
    print("-", row[0])

# --------------------------
# Students in a Course


course = "BS ECE"

cursor.execute(
    """
    SELECT s.full_name

    FROM enrollments e

    JOIN students s
    ON e.student_id = s.id

    JOIN courses c
    ON e.course_id = c.id

    WHERE c.course_code = ?
    """,
    (course,)
)

print("\nSTUDENTS IN COURSE")
print(course)

for row in cursor.fetchall():
    print("-", row[0])

conn.close()
