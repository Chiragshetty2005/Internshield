@echo off
REM InternShield Startup Script for Windows

echo 🛡️  Starting InternShield...

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Node.js is not installed. Please install Node.js 16 or higher.
    pause
    exit /b 1
)

echo ✅ Prerequisites check passed

REM Backend setup
echo 🔧 Setting up backend...
cd backend

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo 📦 Creating Python virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate

REM Install Python dependencies
echo 📚 Checking Python dependencies...
pip show flask >nul 2>&1
if %errorlevel% neq 0 (
    echo 📦 Installing Python dependencies...
    pip install -r ..\requirements.txt
) else (
    echo ✅ Python dependencies already installed
)

REM Download NLTK data
echo 📥 Downloading NLTK data...
python -c "import nltk; nltk.download('punkt', quiet=True); nltk.download('stopwords', quiet=True); nltk.download('vader_lexicon', quiet=True)"

REM Initialize database
echo 🗄️  Initializing database...
python -c "from config.db_config import init_db; init_db()"

REM Start backend
echo 🚀 Starting Flask backend...
start "InternShield Backend" python app.py

cd ..\frontend

REM Install Node.js dependencies
echo 📦 Installing Node.js dependencies...
call npm install

REM Start frontend
echo 🌐 Starting React frontend...
start "InternShield Frontend" npm start

echo ✅ InternShield is starting up!
echo 🔗 Backend: http://localhost:5000
echo 🔗 Frontend: http://localhost:3000
echo.
echo Press any key to exit...
pause >nul