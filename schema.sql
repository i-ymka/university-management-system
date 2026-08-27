-- University Management System (UMS)
-- Data layer: relational schema (SQLite)
-- Implements the Student service of the IUMS (Assignment 2).

CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role          TEXT NOT NULL CHECK (role IN ('admin', 'student')),
    student_id    INTEGER REFERENCES students(id)
);

CREATE TABLE IF NOT EXISTS students (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    matric_no  TEXT NOT NULL UNIQUE,
    name       TEXT NOT NULL,
    programme  TEXT NOT NULL,
    year       INTEGER NOT NULL,
    email      TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS courses (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    code          TEXT NOT NULL UNIQUE,
    title         TEXT NOT NULL,
    credit_hours  INTEGER NOT NULL,
    lecturer      TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS enrolments (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
    course_id  INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
    grade      TEXT,
    UNIQUE (student_id, course_id)
);
