---
marp: true
paginate: true
size: 16:9
style: |
  section {
    font-family: "Segoe UI", Arial, sans-serif;
    color: #1a1a1a;
    background: #ffffff;
    padding: 48px 60px;
  }
  h1 { color: #1f3a5f; font-size: 40px; }
  h2 { color: #1f3a5f; font-size: 30px; }
  strong { color: #1f3a5f; }
  ul { font-size: 24px; line-height: 1.5; }
  p { font-size: 24px; }
  table { font-size: 21px; }
  code { color: #1f3a5f; }
  section.lead { text-align: center; }
  section.lead h1 { font-size: 46px; margin-bottom: 4px; }
  .sub { color: #52606d; font-size: 24px; }
  .tag { color: #52606d; font-size: 20px; }
  header, footer { color: #8a97a5; }
  img { border: 1px solid #d6dbe1; border-radius: 6px; }
footer: "UMS · Final Project · BSE2053 Software Architecture and Design"
---

<!-- _class: lead -->
<!-- _paginate: false -->
<!-- _footer: "" -->

![w:190](slide_assets/logo.png)

# University Management System (UMS)

<span class="sub">A working prototype of the Student service of the IUMS</span>

<br>

**Aleksandra Tarskaia** · 202409010478
BSE2053 — Software Architecture and Design
Lecturer: Dr. Anthony Ugochukwu Nwosu

<span class="tag">🌐 Live: https://ymka.pythonanywhere.com</span>

---

## What is this project?

A small **web application** that a university uses to manage:

- **Students** — add, edit, remove records
- **Courses** — the subjects on offer
- **Enrolments** — who takes what, and their grades

It is **not a mock-up**. It runs on a real server, stores real data in a database, and can be shown live.

**Live now:** https://ymka.pythonanywhere.com

---

## Link to Assignment 2

**Assignment 2** designed the whole university as an **IUMS** — a set of microservices (Student, Learning, Library, Hostel, Finance, HR).

That report was the **plan**. It built nothing.

**This project builds one of those services — the Student service** — and makes it run.

<span class="tag">Microservices at the system level (Assignment 2) · layered architecture inside one service (this project).</span>

---

## Architecture — layered

![h:440](slide_assets/p_arch.png)

<span class="tag">Presentation (templates) → Business logic (Flask) → Data (db.py) → SQLite. Each layer talks only to the one below.</span>

---

## Main features

- Secure **login** with two roles: **admin** and **student**
- Full **CRUD** on student records
- Manage courses and **enrol** students
- Record **grades** for each enrolment
- A student sees **only their own** results
- **Role checks** block pages a user may not open

---

## Demo — Login and roles

![h:420](screenshots/crop/01_login.png)

<span class="tag">Passwords are stored as salted hashes. The role decides what the user can see.</span>

---

## Demo — Admin dashboard

![h:340](screenshots/crop/02_dashboard_admin.png)

<span class="tag">Live counts of students, courses, and enrolments, with quick actions.</span>

---

## Demo — Manage students (CRUD)

![h:330](screenshots/crop/03_students.png)

<span class="tag">Add, edit, and delete student records. Matric numbers must be unique.</span>

---

## Demo — Enrolments and grades

![h:450](screenshots/crop/06_enrolments.png)

<span class="tag">Enrol a student into a course, then record the final grade.</span>

---

## Demo — Student view

![h:300](screenshots/crop/08_my_results.png)

<span class="tag">A student logs in and sees a smaller menu — only their own courses and grades.</span>

---

## Built with

- **Python 3 + Flask** — web requests and business logic
- **Jinja2 + CSS** — the screens
- **SQLite** — one-file database
- **Werkzeug** — password hashing

**Security:** hashed passwords, session login, role guards, and safe parameterised SQL queries.

---

<!-- _class: lead -->
<!-- _footer: "" -->

# Thank you

<span class="sub">University Management System — the Student service of the IUMS, built and running.</span>

<br>

**Try it live:** https://ymka.pythonanywhere.com
**Source code:** github.com/i-ymka/university-management-system

Demo accounts: `admin / admin123` · `aleksandra / student123`
