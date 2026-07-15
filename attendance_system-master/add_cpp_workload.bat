@echo off
REM Use the Visual Studio Installer to modify BuildTools installation and add C++ workload
echo Installing Visual Studio Build Tools with C++ workload...
REM The installer will open a GUI, you need to select "Desktop development with C++" and click Modify
"C:\Program Files (x86)\Microsoft Visual Studio\Installer\vs_installer.exe" --add Microsoft.VisualStudio.Workload.NativeDesktop --path "C:\Program Files (x86)\Microsoft Visual Studio\2022"
