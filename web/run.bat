@echo off
echo Starting JSON Formatter Web Application...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

REM Check if Flask is installed
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo Installing Flask...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo Error: Failed to install Flask
        pause
        exit /b 1
    )
)

REM Run the application
echo Starting Flask server...
echo The application will be available at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
python app.py

REM If there's an error, pause to show the message
if errorlevel 1 (
    echo.
    echo An error occurred while running the application.
    pause
) 