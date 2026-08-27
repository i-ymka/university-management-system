"""University Management System (UMS) — application / business-logic layer.

This is one service of the Integrated University Management System (IUMS)
designed in Assignment 2: the Student service. The system level uses a
microservices style; inside this service a layered architecture is used —
presentation (templates), business logic (this file) and data (db.py).
"""
from functools import wraps

from flask import (Flask, render_template, request, redirect, url_for,
                   session, flash)
from werkzeug.security import check_password_hash

import db

app = Flask(__name__)
app.secret_key = "ums-demo-secret-key"


# ---- security / authentication layer ----
def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped


def admin_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if session.get("role") != "admin":
            flash("Only staff can open this page.", "error")
            return redirect(url_for("dashboard"))
        return view(*args, **kwargs)
    return wrapped


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = db.get_user(request.form["username"].strip())
        if user and check_password_hash(user["password_hash"], request.form["password"]):
            session["user"] = user["username"]
            session["role"] = user["role"]
            session["student_id"] = user["student_id"]
            return redirect(url_for("dashboard"))
        flash("Wrong username or password.", "error")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# ---- dashboard ----
@app.route("/")
@login_required
def dashboard():
    return render_template("dashboard.html", counts=db.counts())


# ---- students (admin) ----
@app.route("/students")
@login_required
@admin_required
def students():
    return render_template("students.html", students=db.list_students())


@app.route("/students/new", methods=["GET", "POST"])
@login_required
@admin_required
def student_new():
    if request.method == "POST":
        f = request.form
        db.add_student(f["matric_no"], f["name"], f["programme"], int(f["year"]), f["email"])
        flash("Student added.", "ok")
        return redirect(url_for("students"))
    return render_template("student_form.html", student=None)


@app.route("/students/<int:sid>/edit", methods=["GET", "POST"])
@login_required
@admin_required
def student_edit(sid):
    if request.method == "POST":
        f = request.form
        db.update_student(sid, f["matric_no"], f["name"], f["programme"], int(f["year"]), f["email"])
        flash("Student updated.", "ok")
        return redirect(url_for("students"))
    return render_template("student_form.html", student=db.get_student(sid))


@app.route("/students/<int:sid>/delete", methods=["POST"])
@login_required
@admin_required
def student_delete(sid):
    db.delete_student(sid)
    flash("Student removed.", "ok")
    return redirect(url_for("students"))


# ---- courses (admin) ----
@app.route("/courses")
@login_required
def courses():
    return render_template("courses.html", courses=db.list_courses())


@app.route("/courses/new", methods=["GET", "POST"])
@login_required
@admin_required
def course_new():
    if request.method == "POST":
        f = request.form
        db.add_course(f["code"], f["title"], int(f["credit_hours"]), f["lecturer"])
        flash("Course added.", "ok")
        return redirect(url_for("courses"))
    return render_template("course_form.html")


@app.route("/courses/<int:cid>/delete", methods=["POST"])
@login_required
@admin_required
def course_delete(cid):
    db.delete_course(cid)
    flash("Course removed.", "ok")
    return redirect(url_for("courses"))


# ---- enrolments ----
@app.route("/enrolments", methods=["GET", "POST"])
@login_required
@admin_required
def enrolments():
    if request.method == "POST":
        db.add_enrolment(int(request.form["student_id"]), int(request.form["course_id"]))
        flash("Enrolment saved.", "ok")
        return redirect(url_for("enrolments"))
    return render_template(
        "enrolments.html",
        enrolments=db.list_enrolments(),
        students=db.list_students(),
        courses=db.list_courses(),
    )


@app.route("/enrolments/<int:eid>/grade", methods=["POST"])
@login_required
@admin_required
def enrolment_grade(eid):
    db.set_grade(eid, request.form["grade"].strip() or None)
    flash("Grade saved.", "ok")
    return redirect(url_for("enrolments"))


# ---- student self-service ----
@app.route("/my-results")
@login_required
def my_results():
    sid = session.get("student_id")
    if not sid:
        flash("This account is not linked to a student record.", "error")
        return redirect(url_for("dashboard"))
    return render_template(
        "my_results.html",
        student=db.get_student(sid),
        rows=db.enrolments_for_student(sid),
    )


if __name__ == "__main__":
    import threading
    import webbrowser

    db.init_db()
    url = "http://127.0.0.1:5000"
    print("\n" + "=" * 54)
    print("  University Management System (UMS) is starting...")
    print("  Open this address in your browser if it does not")
    print("  open automatically:")
    print("      " + url)
    print("  Accounts:  admin / admin123   |   aleksandra / student123")
    print("  Press CTRL+C in this window to stop the server.")
    print("=" * 54 + "\n")
    threading.Timer(1.3, lambda: webbrowser.open(url)).start()
    app.run(port=5000)
