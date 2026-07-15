@echo off
REM Set up Visual Studio Build Tools environment
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\Common7\Tools\VsDevCmd.bat"

REM Add CMake to PATH
set PATH=C:\Program Files\CMake\bin;%PATH%

REM Verify tools are available
echo.
echo === Checking tools ===
cmake --version
python --version
where cl.exe >nul 2>&1 && (echo MSVC compiler found) || (echo MSVC compiler NOT found)

REM Install dlib with verbose output
echo.
echo === Installing dlib (this may take 5-10 minutes) ===
python -m pip install dlib

REM Check result
if %ERRORLEVEL% equ 0 (
    echo.
    echo *** SUCCESS: dlib installed successfully! ***
    echo.
    python -m pip show dlib
) else (
    echo.
    echo *** FAILED: dlib install failed with error code %ERRORLEVEL% ***
    exit /b 1
)
