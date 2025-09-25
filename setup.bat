@echo off
echo 🚀 Setting up StockAnalyser...
echo ================================

REM Check Python version
echo 📋 Checking Python version...
python --version

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo 🎉 Setup complete!
echo ================================
echo To run the application:
echo 1. Activate virtual environment: venv\Scripts\activate.bat
echo 2. Run the app: python app.py
echo 3. Open browser: http://127.0.0.1:5000
echo.
echo To run command-line demo: python StockAnalysis.py
echo To run quick demo: python stock_demo.py
echo.
echo Happy stock analyzing! 📈
pause