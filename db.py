"""Data layer for the University Management System.

Holds the database connection and all CRUD helpers. No business rules live
here; the routes in app.py call these functions to read and write data.
"""
import os
import sqlite3
from werkzeug.security import generate_password_hash

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "ums.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "schema.sql")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(reset=False):
    """Create the tables and add sample data on first run."""
    if reset and os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    conn = get_db()
    with open(SCHEMA_PATH, encoding="utf-8") as f:
        conn.executescript(f.read())
    if conn.execute("SELECT COUNT(*) FROM students").fetchone()[0] == 0:
        _seed(conn)
    conn.commit()
    conn.close()


def _seed(conn):
    students = [
        ("202409010478", "Aleksandra Tarskaia", "Software Engineering", 2, "202409010478@student-city.edu.my"),
        ("202312007781", "Wei Lin Tan", "Computer Science", 3, "wltan@student-city.edu.my"),
        ("202405004410", "Arjun Menon", "Information Technology", 1, "amenon@student-city.edu.my"),
        ("202298001120", "Sofia Ramirez", "Software Engineering", 4, "sramirez@student-city.edu.my"),
    ]
    conn.executemany(
        "INSERT INTO students (matric_no, name, programme, year, email) VALUES (?,?,?,?,?)",
        students,
    )
    courses = [
        ("BSE2053", "Software Architecture and Design", 3, "Dr. Anthony Ugochukwu Nwosu"),
        ("BSE2083", "Software Integration and Improvement", 3, "Dr. Anthony Ugochukwu Nwosu"),
        ("BIT2043", "Artificial Intelligence", 3, "Dr. Lim Chee Kau"),
        ("BIT2073", "Human Computer Interaction", 3, "Ms. Farah Aziz"),
    ]
    conn.executemany(
        "INSERT INTO courses (code, title, credit_hours, lecturer) VALUES (?,?,?,?)",
        courses,
    )
    conn.executemany(
        "INSERT INTO enrolments (student_id, course_id, grade) VALUES (?,?,?)",
        [(1, 1, "A-"), (1, 2, None), (2, 1, "B+"), (3, 3, None), (4, 1, "A")],
    )
    conn.executemany(
        "INSERT INTO users (username, password_hash, role, student_id) VALUES (?,?,?,?)",
        [
            ("admin", generate_password_hash("admin123"), "admin", None),
            ("aleksandra", generate_password_hash("student123"), "student", 1),
        ],
    )


# ---- users ----
def get_user(username):
    conn = get_db()
    row = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
    conn.close()
    return row


# ---- students ----
def list_students():
    conn = get_db()
    rows = conn.execute("SELECT * FROM students ORDER BY name").fetchall()
    conn.close()
    return rows


def get_student(sid):
    conn = get_db()
    row = conn.execute("SELECT * FROM students WHERE id = ?", (sid,)).fetchone()
    conn.close()
    return row


def add_student(matric_no, name, programme, year, email):
    conn = get_db()
    conn.execute(
        "INSERT INTO students (matric_no, name, programme, year, email) VALUES (?,?,?,?,?)",
        (matric_no, name, programme, year, email),
    )
    conn.commit()
    conn.close()


def update_student(sid, matric_no, name, programme, year, email):
    conn = get_db()
    conn.execute(
        "UPDATE students SET matric_no=?, name=?, programme=?, year=?, email=? WHERE id=?",
        (matric_no, name, programme, year, email, sid),
    )
    conn.commit()
    conn.close()


def delete_student(sid):
    conn = get_db()
    conn.execute("DELETE FROM students WHERE id = ?", (sid,))
    conn.commit()
    conn.close()


# ---- courses ----
def list_courses():
    conn = get_db()
    rows = conn.execute("SELECT * FROM courses ORDER BY code").fetchall()
    conn.close()
    return rows


def add_course(code, title, credit_hours, lecturer):
    conn = get_db()
    conn.execute(
        "INSERT INTO courses (code, title, credit_hours, lecturer) VALUES (?,?,?,?)",
        (code, title, credit_hours, lecturer),
    )
    conn.commit()
    conn.close()


def delete_course(cid):
    conn = get_db()
    conn.execute("DELETE FROM courses WHERE id = ?", (cid,))
    conn.commit()
    conn.close()


# ---- enrolments ----
def list_enrolments():
    conn = get_db()
    rows = conn.execute(
        """SELECT e.id, s.name AS student, s.matric_no, c.code, c.title, e.grade
           FROM enrolments e
           JOIN students s ON s.id = e.student_id
           JOIN courses  c ON c.id = e.course_id
           ORDER BY s.name, c.code"""
    ).fetchall()
    conn.close()
    return rows


def enrolments_for_student(sid):
    conn = get_db()
    rows = conn.execute(
        """SELECT c.code, c.title, c.credit_hours, e.grade
           FROM enrolments e JOIN courses c ON c.id = e.course_id
           WHERE e.student_id = ? ORDER BY c.code""",
        (sid,),
    ).fetchall()
    conn.close()
    return rows


def add_enrolment(student_id, course_id):
    conn = get_db()
    conn.execute(
        "INSERT OR IGNORE INTO enrolments (student_id, course_id) VALUES (?,?)",
        (student_id, course_id),
    )
    conn.commit()
    conn.close()


def set_grade(enrol_id, grade):
    conn = get_db()
    conn.execute("UPDATE enrolments SET grade = ? WHERE id = ?", (grade, enrol_id))
    conn.commit()
    conn.close()


def counts():
    conn = get_db()
    c = {
        "students": conn.execute("SELECT COUNT(*) FROM students").fetchone()[0],
        "courses": conn.execute("SELECT COUNT(*) FROM courses").fetchone()[0],
        "enrolments": conn.execute("SELECT COUNT(*) FROM enrolments").fetchone()[0],
    }
    conn.close()
    return c
