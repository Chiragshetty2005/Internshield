# 🛡️ InternShield - Internship Scam Detection System

InternShield is an AI-powered web application designed to protect students from internship scams by analyzing job postings for suspicious patterns and red flags.

## 📋 Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Manual Installation](#manual-installation)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Development](#development)
- [Testing](#testing)
- [Contributing](#contributing)
- [Security Features](#security-features)
- [Troubleshooting](#troubleshooting)

## ✨ Features

### 🔍 **AI-Powered Analysis**
- Natural Language Processing using NLTK
- Sentiment analysis of job postings
- Pattern recognition for common scam indicators
- Risk scoring algorithm (0-100 scale)

### 🚩 **Red Flag Detection**
- **Upfront Payment Requests**: Detects demands for registration fees, training costs
- **Unrealistic Salaries**: Flags suspiciously high compensation offers
- **Urgency Pressure**: Identifies false scarcity and pressure tactics
- **Personal Information Requests**: Warns about premature SSN/banking requests
- **Unprofessional Communication**: Catches generic or scammy language patterns
- **Vague Job Descriptions**: Identifies unclear or "too good to be true" postings

### 🌐 **Domain Verification**
- DNS/MX record validation
- WHOIS domain information lookup
- Free email provider detection
- Website accessibility checks
- Domain age analysis

### 📄 **Multi-Format Support**
- Text paste analysis
- PDF document upload and parsing
- URL analysis (planned feature)
- Drag-and-drop file interface

### 💡 **User-Friendly Interface**
- Clean, responsive React interface
- Real-time analysis results
- Detailed risk breakdowns
- Actionable recommendations
- Mobile-friendly design

## 🛠️ Technology Stack

### Backend
- **Framework**: Flask (Python 3.8+)
- **Database**: SQLite with SQLAlchemy ORM
- **NLP**: NLTK, TextBlob
- **PDF Processing**: PyPDF2
- **Domain Validation**: dnspython, python-whois
- **HTTP Requests**: requests library

### Frontend
- **Framework**: React 18
- **UI Library**: React Bootstrap
- **Routing**: React Router DOM
- **File Upload**: react-dropzone
- **HTTP Client**: Axios
- **Styling**: Bootstrap 5 + Custom CSS

### Development Tools
- **Testing**: pytest (backend), Jest (frontend)
- **Code Formatting**: Black, Flake8
- **Package Management**: pip, npm

## 📁 Project Structure

```
internshield/
│
├── backend/                    # Flask API server
│   ├── app.py                 # Main application entry point
│   ├── routes/
│   │   └── internship_routes.py
│   ├── models/
│   │   └── company.py         # Database models
│   ├── services/
│   │   ├── nlp_analysis.py    # AI/ML analysis logic
│   │   └── domain_check.py    # Domain validation
│   ├── utils/
│   │   └── pdf_parser.py      # PDF processing utilities
│   └── config/
│       └── db_config.py       # Database configuration
│
├── frontend/                   # React web application
│   ├── src/
│   │   ├── components/        # Reusable React components
│   │   ├── pages/            # Page components
│   │   └── services/         # API service functions
│   └── public/               # Static assets
│
├── database/
│   └── init_db.sql           # Database schema
│
├── tests/                    # Test suites
│   ├── backend_test.py
│   └── frontend_test.js
│
├── requirements.txt          # Python dependencies
├── start.bat                # Windows startup script
├── start.sh                 # Linux/Mac startup script
└── README.md               # This file
```

## 📋 Prerequisites

- **Python 3.8 or higher** ([Download Python](https://python.org/downloads/))
- **Node.js 16 or higher** ([Download Node.js](https://nodejs.org/))
- **Git** (optional, for cloning)

### Verify Installation
```bash
python --version  # Should show Python 3.8+
node --version    # Should show v16+
npm --version     # Should show 8+
```

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)

**Windows:**
```cmd
cd internshield
start.bat
```

**Linux/Mac:**
```bash
cd internshield
chmod +x start.sh
./start.sh
```

### Option 2: Manual Setup

1. **Clone or download the project**
2. **Set up the backend:**
   ```bash
   cd backend
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   
   pip install -r ../requirements.txt
   python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('vader_lexicon')"
   python -c "from config.db_config import init_db; init_db()"
   ```

3. **Set up the frontend:**
   ```bash
   cd ../frontend
   npm install
   ```

4. **Start the applications:**
   
   **Terminal 1 (Backend):**
   ```bash
   cd backend
   # Activate virtual environment first
   python app.py
   ```
   
   **Terminal 2 (Frontend):**
   ```bash
   cd frontend
   npm start
   ```

## 🎯 Usage

1. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:5000

2. **Analyze an internship posting:**
   - Navigate to "Analyze Posting"
   - Choose input method:
     - **Text**: Paste the job posting content
     - **PDF**: Upload a PDF document
     - **URL**: Provide a link (coming soon)
   - Click "Analyze Posting"
   - Review the detailed results

3. **Interpret results:**
   - **Risk Score**: 0-100 scale (higher = more suspicious)
   - **Risk Level**: Very Low, Low, Medium, High
   - **Red Flags**: Specific concerning patterns found
   - **Company Info**: Validation of company details
   - **Recommendations**: Actionable advice

## 📚 API Documentation

### Analyze Internship Posting
```http
POST /api/analyze
Content-Type: application/json

{
  "content": "Job posting text content"
}
```

**Response:**
```json
{
  "risk_score": 75,
  "risk_level": "high",
  "red_flags": [
    {
      "type": "upfront_payment",
      "description": "Requests upfront payment or fees",
      "severity": "high"
    }
  ],
  "company_info": {
    "name": "Company Name",
    "email": "contact@company.com",
    "domain_validation": {
      "is_valid": false,
      "confidence_score": 20,
      "warnings": ["Domain uses free email provider"]
    }
  },
  "recommendations": [
    "Exercise extreme caution with this internship posting",
    "Never provide personal financial information upfront"
  ]
}
```

## 🔧 Development

### Backend Development
```bash
cd backend
source venv/bin/activate  # Linux/Mac
# or venv\Scripts\activate  # Windows

# Run tests
pytest tests/

# Format code
black .
flake8 .

# Start development server
python app.py
```

### Frontend Development
```bash
cd frontend

# Start development server
npm start

# Run tests
npm test

# Build for production
npm run build
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest tests/backend_test.py -v
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 🔒 Security Features

- **Input Validation**: All inputs are sanitized and validated
- **File Upload Security**: PDF files are validated before processing
- **Rate Limiting**: API endpoints have built-in protection
- **No Data Storage**: User inputs are not permanently stored
- **Domain Validation**: Comprehensive domain and email verification
- **Error Handling**: Secure error messages that don't leak system info

## 🐛 Troubleshooting

### Common Issues

**1. Python Import Errors**
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

**2. NLTK Data Missing**
```python
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('vader_lexicon')"
```

**3. React Build Errors**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

**4. Database Issues**
```python
python -c "from config.db_config import init_db; init_db()"
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- NLTK team for natural language processing tools
- React team for the frontend framework
- Flask team for the web framework
- Bootstrap team for UI components

---

**⚠️ Disclaimer**: InternShield is a tool to help identify potential scams, but it's not 100% accurate. Always use your best judgment and verify opportunities through official channels.

**Made with ❤️ for student safety** 🛡️

**Protecting students from internship scams through AI-powered analysis**

InternShield is a web application that uses artificial intelligence and natural language processing to analyze internship postings and detect potential scams or fraudulent opportunities. It helps students identify warning signs and make informed decisions about internship applications.

## 🚀 Features

- **AI-Powered Analysis**: Advanced NLP techniques to identify suspicious patterns and red flags
- **Domain Verification**: Validates company email domains and checks business legitimacy  
- **Risk Assessment**: Comprehensive scoring system with detailed explanations
- **PDF Support**: Extract and analyze text from PDF job postings
- **Real-time Analysis**: Get instant results with actionable recommendations
- **User-Friendly Interface**: Clean, intuitive web interface built with React

## 🏗️ Project Structure

```
internshield/
│
├── backend/                    # Python Flask API
│   ├── app.py                 # Main Flask application
│   ├── routes/                # API endpoints
│   ├── models/                # Database models
│   ├── services/              # Business logic
│   ├── utils/                 # Utility functions
│   └── config/                # Configuration files
│
├── frontend/                   # React.js web interface
│   ├── public/                # Static assets
│   ├── src/                   # React components and pages
│   └── package.json           # Node.js dependencies
│
├── database/                   # Database schema and migrations
├── tests/                     # Test suites
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🛠️ Technology Stack

### Backend
- **Framework**: Flask (Python)
- **Database**: SQLite (development) / PostgreSQL (production)
- **NLP**: NLTK, TextBlob
- **PDF Processing**: PyPDF2
- **Domain Validation**: dnspython, python-whois
- **Testing**: pytest

### Frontend
- **Framework**: React.js
- **UI Library**: React Bootstrap
- **HTTP Client**: Axios
- **Routing**: React Router
- **File Upload**: React Dropzone
- **Testing**: Jest, React Testing Library

## 📋 Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn package manager

## 🚀 Installation

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd internshield/backend
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Python dependencies**
   ```bash
   pip install -r ../requirements.txt
   ```

4. **Initialize the database**
   ```bash
   python -c "from config.db_config import init_db; init_db()"
   ```

5. **Download NLTK data**
   ```bash
   python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('vader_lexicon')"
   ```

6. **Run the Flask application**
   ```bash
   python app.py
   ```

The backend API will be available at `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd ../frontend
   ```

2. **Install Node.js dependencies**
   ```bash
   npm install
   ```

3. **Start the development server**
   ```bash
   npm start
   ```

The frontend will be available at `http://localhost:3000`

## 🧪 Testing

### Backend Tests
```bash
cd backend
python -m pytest ../tests/backend_test.py -v
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the backend directory:

```env
# Database
DATABASE_URL=sqlite:///internshield.db

# Flask Configuration
FLASK_ENV=development
SECRET_KEY=your-secret-key-here

# API Configuration
API_RATE_LIMIT=100

# Optional: External APIs
VIRUSTOTAL_API_KEY=your-virustotal-key
WHOIS_API_KEY=your-whois-key
```

### Database Configuration

The application uses SQLite by default for development. For production, configure PostgreSQL:

```env
DATABASE_URL=postgresql://user:password@localhost/internshield
```

## 📊 API Endpoints

### POST `/api/analyze`
Analyze an internship posting for red flags.

**Request Body:**
```json
{
  "content": "Internship posting text...",
  // OR
  "url": "https://example.com/job-posting",
  // OR (for file upload)
  "file": "<PDF file>"
}
```

**Response:**
```json
{
  "risk_score": 75,
  "risk_level": "high",
  "red_flags": [
    {
      "type": "upfront_payment",
      "description": "Requests upfront payment or fees",
      "severity": "high"
    }
  ],
  "company_info": {
    "name": "Company Name",
    "email": "contact@company.com",
    "domain_validation": {
      "is_valid": false,
      "confidence_score": 25,
      "warnings": ["Domain uses free email provider"]
    }
  },
  "recommendations": [
    "Exercise extreme caution with this internship posting",
    "Never provide personal financial information upfront"
  ]
}
```

### POST `/api/report`
Report a suspicious internship posting.

### GET `/api/companies/{company_name}`
Get information about a specific company.

## 🔍 How It Works

1. **Text Analysis**: Uses NLTK and custom regex patterns to identify suspicious language and patterns
2. **Domain Validation**: Checks company email domains for legitimacy using DNS and WHOIS lookups
3. **Risk Scoring**: Combines multiple factors to generate a risk score from 0-100
4. **Red Flag Detection**: Identifies specific warning signs like upfront payments, unrealistic salaries, etc.
5. **Recommendations**: Provides actionable advice based on the analysis results

## 🚨 Warning Signs Detected

- **Upfront Payments**: Requests for registration fees, training costs, or deposits
- **Unrealistic Compensation**: Extremely high pay for minimal work
- **Urgency Pressure**: "Limited time" or "act now" tactics
- **Vague Descriptions**: Lack of specific job details or requirements  
- **Personal Information Requests**: Asking for SSN, bank details, or ID copies
- **Unprofessional Communication**: Poor grammar, generic emails, or free email providers
- **Domain Issues**: Suspicious or unverified company domains

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

If you encounter any issues or have questions:

1. Check the existing issues on GitHub
2. Create a new issue with detailed information
3. Contact the development team

## 🔮 Roadmap

- [ ] URL scraping and analysis
- [ ] Machine learning model for improved detection
- [ ] User accounts and analysis history
- [ ] Mobile application
- [ ] Integration with job boards
- [ ] Real-time scam database
- [ ] Browser extension
- [ ] Multi-language support

## ⚖️ Disclaimer

InternShield is a tool to help identify potential red flags in internship postings. It should not be the sole factor in making decisions about internship opportunities. Always verify information through official channels and trust your instincts.

---

**Made with ❤️ for student safety**