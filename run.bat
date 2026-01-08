@echo off
echo ========================================
echo  AI PowerPoint Generator
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.9+ from https://python.org
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies if needed
if not exist "venv\.installed" (
    echo [INFO] Installing dependencies...
    pip install --upgrade pip
    pip install -r requirements.txt
    echo. > venv\.installed
)

REM Run the application
echo [INFO] Starting AI PowerPoint Generator...
echo.
python main.py %*

REM Keep window open on error
if errorlevel 1 (
    echo.
    echo [ERROR] Application exited with an error
    pause
)
