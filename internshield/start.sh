#!/bin/bash

# InternShield Startup Script
echo "🛡️  Starting InternShield..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 16 or higher."
    exit 1
fi

echo "✅ Prerequisites check passed"

# Backend setup
echo "🔧 Setting up backend..."
cd backend

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install Python dependencies
echo "📚 Installing Python dependencies..."
pip install -r ../requirements.txt

# Download NLTK data
echo "📥 Downloading NLTK data..."
python -c "import nltk; nltk.download('punkt', quiet=True); nltk.download('stopwords', quiet=True); nltk.download('vader_lexicon', quiet=True)"

# Initialize database
echo "🗄️  Initializing database..."
python -c "from config.db_config import init_db; init_db()"

# Start backend in background
echo "🚀 Starting Flask backend..."
python app.py &
BACKEND_PID=$!

cd ../frontend

# Install Node.js dependencies
echo "📦 Installing Node.js dependencies..."
npm install

# Start frontend
echo "🌐 Starting React frontend..."
npm start &
FRONTEND_PID=$!

echo "✅ InternShield is starting up!"
echo "🔗 Backend: http://localhost:5000"
echo "🔗 Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop both servers"

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID