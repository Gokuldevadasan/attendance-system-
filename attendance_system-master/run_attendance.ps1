# PowerShell script to run the attendance system
Write-Host "Smart Attendance System" -ForegroundColor Green
Write-Host "======================" -ForegroundColor Green
Write-Host ""
Write-Host "Choose an option:"
Write-Host "1. Run in Demo Mode (recommended for testing)"
Write-Host "2. Run with Camera (requires real student photos)"
Write-Host ""

$choice = Read-Host "Enter your choice (1 or 2)"

switch ($choice) {
    "1" {
        Write-Host "Running in Demo Mode..." -ForegroundColor Yellow
        & ".\\.venv\\Scripts\\python.exe" attendance_system.py --demo
    }
    "2" {
        Write-Host "Running with Camera..." -ForegroundColor Yellow
        & ".\\.venv\\Scripts\\python.exe" attendance_system.py
    }
    default {
        Write-Host "Invalid choice. Running Demo Mode by default..." -ForegroundColor Red
        & ".\\.venv\\Scripts\\python.exe" attendance_system.py --demo
    }
}

Write-Host ""
Write-Host "Press any key to continue..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")