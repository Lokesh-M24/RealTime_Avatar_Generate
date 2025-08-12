@echo off
echo Installing Python dependencies for Real-Time Character Matcher...

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH.
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo Installing required packages...
pip install -r requirements.txt

REM Check installation
echo Verifying installation...
python -c "import cv2, mediapipe, numpy; print('All packages installed successfully!')"

if errorlevel 1 (
    echo Installation failed! Please check error messages above.
    pause
    exit /b 1
)

echo.
echo Installation completed successfully!
echo You can now run the detection system with run_detection.bat
pause