@echo off
echo.
echo  =======================================
echo   FAQ Chatbot - Starting Web Server
echo  =======================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo  ERROR: Python not found. Please install Python 3.8+ and try again.
    pause
    exit /b 1
)

REM Run setup if first time (packages not yet installed)
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo  First-time setup: installing dependencies...
    python setup.py
    if errorlevel 1 (
        echo  Setup failed. Please run: pip install -r requirements.txt
        pause
        exit /b 1
    )
)

echo  Starting server at http://127.0.0.1:5000
echo  Press Ctrl+C to stop.
echo.
python app.py
pause
