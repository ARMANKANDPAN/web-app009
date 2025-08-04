@echo off
echo Starting Biswaroop Solution Website Simple Server...

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed! Please install Python 3.7 or higher.
    echo Visit https://www.python.org/downloads/ to download Python.
    pause
    exit /b
)

REM Install Pillow if not already installed
pip install Pillow

REM Process images using Pillow
echo Processing images with Pillow...
python convert_images.py

REM Run the simple server
python simple_server.py

pause