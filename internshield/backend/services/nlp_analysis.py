import re
import nltk
import os
from nltk.sentiment import SentimentIntensityAnalyzer
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
import logging

# Ensure NLTK data directory is set correctly
nltk_data_dir = os.path.join(os.path.expanduser('~'), 'AppData', 'Roaming', 'nltk_data')
if os.path.exists(nltk_data_dir):
    nltk.data.path.append(nltk_data_dir)

# Download required NLTK data with better error handling
required_packages = ['punkt', 'stopwords', 'vader_lexicon']
for package in required_packages:
    try:
        if package == 'punkt':
            nltk.data.find('tokenizers/punkt')
        elif package == 'stopwords':
            nltk.data.find('corpora/stopwords')
        elif package == 'vader_lexicon':
            nltk.data.find('vader_lexicon')
    except LookupError:
        print(f"Downloading NLTK package: {package}")
        try:
            nltk.download(package, quiet=True)
        except Exception as e:
            print(f"Warning: Could not download {package}: {e}")
            logging.warning(f"NLTK package {package} download failed: {e}")

class InternshipAnalyzer:
    def __init__(self):
        try:
            self.sia = SentimentIntensityAnalyzer()
        except Exception as e:
            print(f"Warning: Could not initialize SentimentIntensityAnalyzer: {e}")
            self.sia = None
            
        try:
            self.stop_words = set(stopwords.words('english'))
        except Exception as e:
            print(f"Warning: Could not load stopwords: {e}")
            # Fallback to basic stopwords
            self.stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'being'}
    
    def safe_word_tokenize(self, text):
        """Tokenize words with fallback"""
        try:
            return word_tokenize(text)
        except:
            # Simple fallback tokenization
            return re.findall(r'\b\w+\b', text.lower())
    
    def safe_sent_tokenize(self, text):
        """Tokenize sentences with fallback"""
        try:
            return sent_tokenize(text)
        except:
            # Simple fallback sentence splitting
            return re.split(r'[.!?]+', text)
        
        # Define red flag patterns
        self.red_flag_patterns = {
            'upfront_payment': [
                r'pay.*\$\d+.*upfront',
                r'registration.*fee',
                r'training.*fee.*required',
                r'deposit.*required',
                r'membership.*fee'
            ],
            'unrealistic_salary': [
                r'\$\d{3,4}.*per.*day',
                r'\$\d{4,5}.*per.*week',
                r'earn.*\$\d{4,}.*weekly',
                r'make.*\$\d{3,}.*daily'
            ],
            'vague_description': [
                r'work from home.*easy money',
                r'no experience.*required.*high pay',
                r'simple.*tasks.*big.*money',
                r'copy.*paste.*earn.*money'
            ],
            'urgency_pressure': [
                r'limited.*spots.*available',
                r'act.*now.*positions.*filling.*fast',
                r'immediate.*start',
                r'hurry.*limited.*time'
            ],
            'personal_info_request': [
                r'send.*social.*security.*number',
                r'provide.*bank.*details',
                r'send.*copy.*of.*id',
                r'wire.*transfer'
            ],
            'unprofessional_communication': [
                r'dear.*friend',
                r'congratulations.*you.*have.*been.*selected',
                r'guaranteed.*income',
                r'100%.*legitimate'
            ]
        }
    
    def extract_company_info(self, text):
        """Extract company name and email from text"""
        company_info = {
            'company_name': '',
            'company_email': ''
        }
        
        # Extract email addresses
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        if emails:
            company_info['company_email'] = emails[0]
        
        # Extract company name using improved patterns
        company_patterns = [
            # Pattern 1: Company with legal suffixes (Inc, Corp, LLC, etc.)
            r'\b([A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+)*)\s+(?:Inc\.?|Corp\.?|Corporation|LLC|Ltd\.?|Limited|Company|Co\.?)\b',
            
            # Pattern 2: Company + "is hiring/seeking/looking"
            r'\b([A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+)*)\s+(?:is\s+(?:hiring|seeking|looking|recruiting))',
            
            # Pattern 3: "at [Company]" with legal suffix or punctuation
            r'\bat\s+([A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+)?)\s*(?:Inc\.?|Corp\.?|Corporation|LLC|Ltd\.?|Limited|Company|Co\.?|!|\.|,|$)',
            
            # Pattern 3b: Simple "at [Company]!" pattern
            r'\bat\s+([A-Z][A-Za-z]+)\s*!',
            
            # Pattern 3.5: "Join [Company]" but extract only the company name
            r'join\s+([A-Z][A-Za-z]+)\s+(?:Inc\.?|Corp\.?|Corporation|LLC|Ltd\.?|Limited|Company|Co\.?|as)',
            
            # Pattern 4: "[Company] internship" or "[Company] program"
            r'\b([A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+)*?)\s+(?:internship|intern\s|program)',
            
            # Pattern 5: Email domain extraction (fallback)
            r'@([A-Za-z0-9-]+)\.(?:com|org|net|edu)',
        ]
        
        for i, pattern in enumerate(company_patterns):
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                if i == 6:  # Email domain pattern (now index 6)
                    # Extract company name from email domain
                    domain = matches[0].lower()
                    # Common domain to company name mappings
                    domain_mappings = {
                        'google': 'Google',
                        'microsoft': 'Microsoft',
                        'amazon': 'Amazon',
                        'apple': 'Apple',
                        'meta': 'Meta',
                        'facebook': 'Facebook',
                        'netflix': 'Netflix',
                        'uber': 'Uber',
                        'airbnb': 'Airbnb',
                        'twitter': 'Twitter',
                        'linkedin': 'LinkedIn',
                        'salesforce': 'Salesforce',
                        'oracle': 'Oracle',
                        'adobe': 'Adobe',
                        'intel': 'Intel',
                        'nvidia': 'NVIDIA',
                        'tesla': 'Tesla'
                    }
                    company_name = domain_mappings.get(domain, domain.capitalize())
                    company_info['company_name'] = company_name
                    break
                else:
                    company_name = matches[0].strip()
                    # Clean up common issues
                    company_name = re.sub(r'\s+', ' ', company_name)  # Multiple spaces
                    company_name = company_name.title()  # Proper case
                    
                    # Filter out common false positives and short names
                    false_positives = [
                        'Join', 'Work', 'Team', 'Careers', 'Jobs', 'Apply', 'Contact', 
                        'Exciting', 'Great', 'Amazing', 'Opportunity', 'Position',
                        'Remote', 'Full', 'Part', 'Time'
                    ]
                    
                    # Additional validation: check if it looks like a real company name
                    if (company_name not in false_positives and 
                        len(company_name) > 1 and 
                        len(company_name.split()) <= 4 and  # Not too many words
                        not company_name.lower().startswith(('the ', 'our ', 'this ', 'that '))):
                        
                        # Clean up "Join Company" to just "Company"
                        if company_name.lower().startswith('join '):
                            company_name = company_name[5:].strip()
                        
                        company_info['company_name'] = company_name
                        break
        
        # If still no company name and we have an email, try extracting from email domain
        if not company_info['company_name'] and company_info['company_email']:
            domain = company_info['company_email'].split('@')[1].split('.')[0]
            # Common domain to company name mappings
            domain_mappings = {
                'google': 'Google',
                'microsoft': 'Microsoft', 
                'amazon': 'Amazon',
                'apple': 'Apple',
                'meta': 'Meta',
                'facebook': 'Facebook',
                'netflix': 'Netflix',
                'uber': 'Uber',
                'airbnb': 'Airbnb',
                'twitter': 'Twitter',
                'x': 'X (Twitter)',
                'linkedin': 'LinkedIn',
                'salesforce': 'Salesforce',
                'oracle': 'Oracle',
                'adobe': 'Adobe',
                'intel': 'Intel',
                'nvidia': 'NVIDIA',
                'tesla': 'Tesla',
                'spotify': 'Spotify',
                'dropbox': 'Dropbox',
                'slack': 'Slack',
                'zoom': 'Zoom'
            }
            company_info['company_name'] = domain_mappings.get(domain.lower(), domain.capitalize())
        
        return company_info
    
    def check_red_flags(self, text):
        """Check for various red flags in the text"""
        red_flags = []
        text_lower = text.lower()
        
        for flag_type, patterns in self.red_flag_patterns.items():
            for pattern in patterns:
                if re.search(pattern, text_lower):
                    red_flags.append({
                        'type': flag_type,
                        'description': self.get_flag_description(flag_type),
                        'severity': self.get_flag_severity(flag_type)
                    })
                    break  # Only add each flag type once
        
        return red_flags
    
    def get_flag_description(self, flag_type):
        """Get human-readable description for red flag types"""
        descriptions = {
            'upfront_payment': 'Requests upfront payment or fees',
            'unrealistic_salary': 'Offers unrealistically high salary',
            'vague_description': 'Job description is vague or too good to be true',
            'urgency_pressure': 'Creates false urgency to pressure quick decisions',
            'personal_info_request': 'Requests sensitive personal information',
            'unprofessional_communication': 'Uses unprofessional or scammy language'
        }
        return descriptions.get(flag_type, 'Unknown red flag')
    
    def get_flag_severity(self, flag_type):
        """Get severity level for different flag types"""
        severity_map = {
            'upfront_payment': 'high',
            'unrealistic_salary': 'medium',
            'vague_description': 'medium',
            'urgency_pressure': 'medium',
            'personal_info_request': 'high',
            'unprofessional_communication': 'low'
        }
        return severity_map.get(flag_type, 'low')
    
    def calculate_risk_score(self, red_flags, sentiment_score):
        """Calculate overall risk score based on red flags and sentiment"""
        base_score = 0
        
        # Add points based on red flags
        for flag in red_flags:
            if flag['severity'] == 'high':
                base_score += 30
            elif flag['severity'] == 'medium':
                base_score += 20
            else:
                base_score += 10
        
        # Adjust based on sentiment (negative sentiment might indicate problems)
        if sentiment_score < -0.1:
            base_score += 10
        elif sentiment_score > 0.1:
            base_score -= 5
        
        # Cap at 100
        return min(base_score, 100)
    
    def get_risk_level(self, risk_score):
        """Convert risk score to risk level"""
        if risk_score >= 70:
            return 'high'
        elif risk_score >= 40:
            return 'medium'
        elif risk_score >= 20:
            return 'low'
        else:
            return 'very_low'
    
    def generate_recommendations(self, risk_level, red_flags):
        """Generate recommendations based on analysis"""
        recommendations = []
        
        if risk_level in ['high', 'medium']:
            recommendations.append("Exercise extreme caution with this internship posting")
            recommendations.append("Verify the company's legitimacy through official channels")
            recommendations.append("Never provide personal financial information upfront")
        
        if any(flag['type'] == 'upfront_payment' for flag in red_flags):
            recommendations.append("Legitimate employers never ask for upfront payments")
        
        if any(flag['type'] == 'personal_info_request' for flag in red_flags):
            recommendations.append("Do not provide SSN or banking details until after official hiring")
        
        if risk_level == 'low':
            recommendations.append("This appears to be a legitimate opportunity, but still verify details")
        
        recommendations.append("Research the company online and check for reviews")
        recommendations.append("Contact the company through official channels to verify the posting")
        
        return recommendations

def analyze_internship_text(text):
    """Main function to analyze internship posting text"""
    try:
        analyzer = InternshipAnalyzer()
        
        # Extract company information
        company_info = analyzer.extract_company_info(text)
        
        # Check for red flags
        red_flags = analyzer.check_red_flags(text)
        
        # Analyze sentiment
        sentiment_scores = analyzer.sia.polarity_scores(text)
        sentiment_score = sentiment_scores['compound']
        
        # Calculate risk score
        risk_score = analyzer.calculate_risk_score(red_flags, sentiment_score)
        risk_level = analyzer.get_risk_level(risk_score)
        
        # Generate recommendations
        recommendations = analyzer.generate_recommendations(risk_level, red_flags)
        
        return {
            'company_name': company_info['company_name'],
            'company_email': company_info['company_email'],
            'risk_score': risk_score,
            'risk_level': risk_level,
            'red_flags': red_flags,
            'sentiment_score': sentiment_score,
            'recommendations': recommendations
        }
    
    except Exception as e:
        logging.error(f"Error in NLP analysis: {str(e)}")
        return {
            'company_name': '',
            'company_email': '',
            'risk_score': 50,
            'risk_level': 'medium',
            'red_flags': [],
            'sentiment_score': 0,
            'recommendations': ['Unable to analyze posting - please review manually']
        }