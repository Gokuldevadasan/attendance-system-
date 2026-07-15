@echo off
setlocal enabledelayedexpansion

REM === Visual Studio Build Tools + CMake + dlib installation ===

REM Step 1: Initialize Visual Studio Build Tools environment
echo.
echo [1/3] Setting up Visual Studio 2022 Build Tools environment...
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\Common7\Tools\VsDevCmd.bat" >nul 2>&1
if errorlevel 1 (
    echo ERROR: Failed to initialize Visual Studio Build Tools
    exit /b 1
)
echo [OK] VS Build Tools environment initialized

REM Step 2: Add CMake to PATH
echo.
echo [2/3] Adding CMake to PATH...
set PATH=C:\Program Files\CMake\bin;%PATH%

REM Verify tools
echo.
echo [Verification] Checking required tools...
cmake --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: CMake not found in PATH
    exit /b 1
)
echo [OK] CMake found

cl.exe >nul 2>&1
if errorlevel 1 (
    echo [WARNING] MSVC compiler not responding to version check, but path may be set
) else (
    echo [OK] MSVC compiler found
)

REM Step 3: Install dlib
echo.
echo [3/3] Installing dlib (this may take several minutes)...
echo.
python -m pip install dlib

if errorlevel 1 (
    echo.
    echo [ERROR] dlib installation FAILED
    exit /b 1
)

echo.
echo ============================================
echo [SUCCESS] dlib installed successfully!
echo ============================================
python -m pip show dlib
echo.
endlocal
