# University Management System (UMS)

A small web application that manages students, courses, and enrolments for a university.
It is the working prototype of the **Student service** of the IUMS designed in Assignment 2.

BSE2053 — Software Architecture and Design · City University Malaysia
Aleksandra Tarskaia · 202409010478

## How to run

**Easiest (Windows):** double-click **`run.bat`**. A browser window opens by itself.

**Or from a terminal:**

```
pip install flask
python app.py
```

Then, if the browser did not open on its own, go to:

```
http://127.0.0.1:5000
```

To stop the server, press **CTRL+C** in the console window.

## Demo accounts

| Username    | Password    | Role    | Can do                                        |
|-------------|-------------|---------|-----------------------------------------------|
| admin       | admin123    | staff   | manage students, courses, enrolments, grades  |
| aleksandra  | student123  | student | see only their own courses and results        |

## Project structure

```
app.py            business-logic layer  (Flask routes, authentication)
db.py             data-access layer     (all database CRUD functions)
schema.sql        database tables       (SQLite)
templates/        presentation layer    (HTML pages, Jinja2)
static/style.css  page styling
ums.db            the SQLite database (created on first run)
screenshots/      screenshots used in the report
presentation.md   source of the demo slides (Marp)
```

## Architecture

Layered architecture inside one microservice:
**Presentation (templates) → Business logic (Flask) → Data access (db.py) → SQLite.**
Each layer talks only to the layer below it. See the project report for the full design,
sequence diagram, and activity diagram.

## Tech

Python 3, Flask, Jinja2, SQLite, Werkzeug (password hashing). No internet connection needed.
