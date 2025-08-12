@echo off
echo Starting Real-Time Face Detection...

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Run the main detection script
python main.py

REM Keep window open if there's an error
if errorlevel 1 (
    echo.
    echo Detection script encountered an error.
    pause
)