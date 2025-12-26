@echo off
REM Quick setup script for Windows users
REM Double-click this file to set up the virtual environment

echo.
echo ========================================
echo   Mobile Robots Project Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from python.org
    pause
    exit /b 1
)

echo [1/4] Checking Python installation...
python --version
echo.

REM Create virtual environment
echo [2/4] Creating virtual environment...
if exist venv (
    echo Virtual environment already exists!
    echo Delete 'venv' folder to recreate it.
    echo.
) else (
    python -m venv venv
    echo Virtual environment created!
    echo.
)

REM Activate and install
echo [3/4] Activating virtual environment...
call venv\Scripts\activate.bat

echo [4/4] Installing dependencies...
echo This may take 1-2 minutes...
pip install --upgrade pip
pip install -r requirements.txt

echo.
echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Open VSCode in this folder
echo 2. Press Ctrl+Shift+P
echo 3. Type "Python: Select Interpreter"
echo 4. Choose ./venv/Scripts/python.exe
echo 5. Open notebooks/module_2_robot_models/01_differential_drive.ipynb
echo.
echo To activate venv manually:
echo   venv\Scripts\activate
echo.

pause
