-- InternShield Database Schema
-- Database: internshield

-- Create companies table
CREATE TABLE IF NOT EXISTS companies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(255) NOT NULL,
    domain VARCHAR(255),
    email VARCHAR(255),
    website VARCHAR(500),
    reputation_score REAL DEFAULT 0.0,
    is_verified BOOLEAN DEFAULT FALSE,
    is_flagged BOOLEAN DEFAULT FALSE,
    report_count INTEGER DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Create internship_reports table
CREATE TABLE IF NOT EXISTS internship_reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name VARCHAR(255) NOT NULL,
    company_email VARCHAR(255),
    posting_url VARCHAR(500),
    posting_content TEXT,
    risk_score REAL,
    risk_level VARCHAR(50),
    red_flags TEXT, -- JSON string of red flags
    reporter_ip VARCHAR(45),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Create users table (for future user authentication)
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    is_verified BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Create analysis_history table (to track user's analysis history)
CREATE TABLE IF NOT EXISTS analysis_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    company_name VARCHAR(255),
    risk_score REAL,
    risk_level VARCHAR(50),
    analysis_data TEXT, -- JSON string of full analysis
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Create suspicious_patterns table (to track evolving scam patterns)
CREATE TABLE IF NOT EXISTS suspicious_patterns (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pattern_type VARCHAR(100) NOT NULL,
    pattern_regex VARCHAR(500) NOT NULL,
    description TEXT,
    severity VARCHAR(20) DEFAULT 'medium',
    is_active BOOLEAN DEFAULT TRUE,
    detection_count INTEGER DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Create domain_blacklist table
CREATE TABLE IF NOT EXISTS domain_blacklist (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    domain VARCHAR(255) UNIQUE NOT NULL,
    reason TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Insert some initial suspicious patterns
INSERT OR IGNORE INTO suspicious_patterns (pattern_type, pattern_regex, description, severity) VALUES
('upfront_payment', 'pay.*\$\d+.*upfront|registration.*fee|training.*fee.*required', 'Requests upfront payment or fees', 'high'),
('unrealistic_salary', '\$\d{3,4}.*per.*day|\$\d{4,5}.*per.*week', 'Offers unrealistically high salary', 'medium'),
('urgency_pressure', 'limited.*spots.*available|act.*now.*positions.*filling.*fast', 'Creates false urgency', 'medium'),
('personal_info_request', 'send.*social.*security.*number|provide.*bank.*details', 'Requests sensitive personal information', 'high'),
('unprofessional_communication', 'dear.*friend|congratulations.*you.*have.*been.*selected', 'Uses unprofessional language', 'low');

-- Insert common free email domains to watch for
INSERT OR IGNORE INTO domain_blacklist (domain, reason) VALUES
('gmail.com', 'Free email provider - companies should use professional domains'),
('yahoo.com', 'Free email provider - companies should use professional domains'),
('hotmail.com', 'Free email provider - companies should use professional domains'),
('outlook.com', 'Free email provider - companies should use professional domains'),
('aol.com', 'Free email provider - companies should use professional domains');

-- Create indexes for better performance
CREATE INDEX IF NOT EXISTS idx_companies_name ON companies(name);
CREATE INDEX IF NOT EXISTS idx_companies_domain ON companies(domain);
CREATE INDEX IF NOT EXISTS idx_reports_company_name ON internship_reports(company_name);
CREATE INDEX IF NOT EXISTS idx_reports_risk_level ON internship_reports(risk_level);
CREATE INDEX IF NOT EXISTS idx_reports_created_at ON internship_reports(created_at);
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_analysis_history_user_id ON analysis_history(user_id);
CREATE INDEX IF NOT EXISTS idx_domain_blacklist_domain ON domain_blacklist(domain);

-- Create triggers to update the updated_at timestamp
CREATE TRIGGER IF NOT EXISTS update_companies_timestamp 
    AFTER UPDATE ON companies
    FOR EACH ROW
    BEGIN
        UPDATE companies SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
    END;

CREATE TRIGGER IF NOT EXISTS update_users_timestamp 
    AFTER UPDATE ON users
    FOR EACH ROW
    BEGIN
        UPDATE users SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
    END;

CREATE TRIGGER IF NOT EXISTS update_suspicious_patterns_timestamp 
    AFTER UPDATE ON suspicious_patterns
    FOR EACH ROW
    BEGIN
        UPDATE suspicious_patterns SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
    END;