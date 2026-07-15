@echo off
REM Launch Visual Studio Installer to add C++ workload
REM This will open the GUI where you need to manually select the workload

echo Launching Visual Studio Installer...
echo.
echo INSTRUCTIONS:
echo 1. A GUI window will open
echo 2. Find "Visual Studio Build Tools 2022"
echo 3. Click "Modify" (or the three-dot menu)
echo 4. Check "Desktop development with C++"
echo 5. Click "Modify" at the bottom right
echo 6. Wait for installation to complete (5-10 minutes)
echo 7. Close the installer when done
echo.

REM Launch the installer
start "" "C:\Program Files (x86)\Microsoft Visual Studio\Installer\vs_installer.exe"

REM Wait a bit for the installer to launch
timeout /t 3 /nobreak

echo.
echo Installer launched. Please follow the instructions above.
echo Once you've completed the C++ workload installation, close this window
echo and we'll proceed with installing dlib.
echo.
pause
