@echo off
REM AI PowerPoint Generator - Web Interface Launcher
echo.
echo ========================================
echo   AI PowerPoint Generator - Web App
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo Error: Failed to create virtual environment
        echo Please ensure Python 3.9+ is installed
        pause
        exit /b 1
    )
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/upgrade dependencies
echo.
echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

REM Create necessary directories
if not exist "data" mkdir data
if not exist "data\uploads" mkdir data\uploads
if not exist "output" mkdir output
if not exist "output\charts" mkdir output\charts

REM Check for API key
if not exist ".env" (
    echo.
    echo ========================================
    echo   IMPORTANT: API Key Setup
    echo ========================================
    echo.
    echo No .env file found. You'll need to set your API key in the web interface.
    echo.
    echo Get your free API key from:
    echo https://makersuite.google.com/app/apikey
    echo.
    pause
)

REM Launch Streamlit app
echo.
echo ========================================
echo   Launching Web Interface...
echo ========================================
echo.
echo The app will open in your default browser.
echo Press Ctrl+C to stop the server.
echo.

streamlit run web_app.py

REM Keep window open if there's an error
if errorlevel 1 (
    echo.
    echo Error: Failed to start the application
    pause
)
