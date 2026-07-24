@echo off
REM DermaSense AI - Setup Script for Windows

echo.
echo 🎯 Setting up DermaSense AI Backend...
echo.

REM Create virtual environment
python -m venv venv

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Upgrade pip
python -m pip install --upgrade pip setuptools wheel

REM Install dependencies
pip install Flask==2.3.3 Flask-CORS==4.0.0 opencv-python==4.8.0.76 numpy==1.24.3 Pillow==10.0.0 Werkzeug==2.3.7

echo.
echo ✅ Setup complete!
echo 🚀 To start the backend, run:
echo    venv\Scripts\activate
echo    python app.py
echo.
pause