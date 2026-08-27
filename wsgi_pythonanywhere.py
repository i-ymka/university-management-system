"""WSGI entry point for PythonAnywhere.

On PythonAnywhere, open the Web tab, and in the "WSGI configuration file"
replace ALL of its content with the lines below, changing USERNAME to your
PythonAnywhere username. This imports the Flask app and creates the database
on first load.
"""
import os
import sys

# --- change USERNAME to your PythonAnywhere username ---
PROJECT = "/home/USERNAME/university-management-system"

if PROJECT not in sys.path:
    sys.path.insert(0, PROJECT)

import db  # noqa: E402
db.init_db()

from app import app as application  # noqa: E402
