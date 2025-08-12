@echo off
echo Starting Real-Time Character Matcher System...
echo.

REM Change to project directory
cd /d "%~dp0"

REM Check if Python environment is set up
if not exist "python_cv\venv" (
    echo Python environment not found. Running installation...
    cd python_cv
    call install.bat
    cd ..
)

REM Start Python detection in background
echo Starting face detection system...
start "Face Detection" cmd /k "cd python_cv && call run_detection.bat"

REM Wait a moment for Python to start
timeout /t 3 /nobreak >nul

echo.
echo Instructions:
echo 1. Python face detection is now running in a separate window
echo 2. Open Unity and load the project from: unity_project/
echo 3. Open the main scene and press Play
echo 4. Stand in front of your camera
echo 5. Press 'q' in the Python window to quit detection
echo.
echo Unity Project Location: %~dp0unity_project\
echo.
pause