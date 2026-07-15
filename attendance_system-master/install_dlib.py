#!/usr/bin/env python3
"""
Standalone dlib installation script for Windows with Visual Studio Build Tools
"""
import subprocess
import sys
import os
from pathlib import Path

def run_command(cmd, description):
    """Run a command and report status"""
    print(f"\n[*] {description}")
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=False)
        print(f"[✓] {description} - SUCCESS")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[✗] {description} - FAILED (exit code {e.returncode})")
        return False

def main():
    print("=" * 70)
    print("dlib Installation Script for Windows")
    print("=" * 70)
    
    # Build the command to setup Visual Studio environment and install dlib
    vs_env_script = r"C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\Common7\Tools\VsDevCmd.bat"
    cmake_path = r"C:\Program Files\CMake\bin"
    
    # Create a single command that sets up environment and installs dlib
    install_cmd = (
        f'cmd /c "call "{vs_env_script}" && '
        f'set PATH={cmake_path};%PATH% && '
        f'python -m pip install --upgrade pip setuptools wheel && '
        f'python -m pip install dlib"'
    )
    
    print("\n[Step 1] Verifying tools...")
    verify_cmd = (
        f'cmd /c "call "{vs_env_script}" && '
        f'set PATH={cmake_path};%PATH% && '
        f'cmake --version && '
        f'where cl.exe && '
        f'python --version"'
    )
    run_command(verify_cmd, "Verifying CMake, MSVC, and Python")
    
    print("\n[Step 2] Installing dlib...")
    print("[!] This will take 5-15 minutes. Please wait...\n")
    
    if run_command(install_cmd, "Installing dlib"):
        print("\n" + "=" * 70)
        print("SUCCESS: dlib installed successfully!")
        print("=" * 70)
        
        # Verify installation
        verify_install_cmd = f'python -m pip show dlib'
        print("\nVerifying installation:")
        subprocess.run(verify_install_cmd, shell=True)
        return 0
    else:
        print("\n" + "=" * 70)
        print("FAILED: dlib installation did not complete successfully")
        print("=" * 70)
        return 1

if __name__ == "__main__":
    sys.exit(main())
