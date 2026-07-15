@echo off
echo Starting Smart Attendance System...
echo.
echo Choose an option:
echo 1. Run in Demo Mode (recommended for testing)
echo 2. Run with Camera (requires real student photos)
echo.
set /p choice="Enter your choice (1 or 2): "

if %choice%==1 (
    echo Running in Demo Mode...
    ".\\.venv\\Scripts\\python.exe" attendance_system.py --demo
) else if %choice%==2 (
    echo Running with Camera...
    ".\\.venv\\Scripts\\python.exe" attendance_system.py
) else (
    echo Invalid choice. Running Demo Mode by default...
    ".\\.venv\\Scripts\\python.exe" attendance_system.py --demo
)

pause