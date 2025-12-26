@echo off
REM Mobile Robot Simulator - Quick Launch
REM Double-click this file to run the simulator

echo.
echo ========================================
echo   Mobile Robot Simulator
echo ========================================
echo.

REM Check if virtual environment exists
if not exist venv (
    echo ERROR: Virtual environment not found!
    echo Please run setup_venv.bat first.
    pause
    exit /b 1
)

echo Starting simulator...
echo.

REM Activate venv and run simulator
call venv\Scripts\activate.bat
cd simulator
python main.py

REM Return to project root
cd ..

REM If error occurred, show message
if %errorlevel% neq 0 (
    echo.
    echo ========================================
    echo   Simulator exited with error
    echo ========================================
    echo.
    pause
)
