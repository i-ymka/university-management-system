@echo off
REM Double-click this file to start the University Management System.
cd /d "%~dp0"
echo Installing Flask if needed...
python -m pip install --quiet flask
echo Starting the system... a browser window will open shortly.
python app.py
pause
