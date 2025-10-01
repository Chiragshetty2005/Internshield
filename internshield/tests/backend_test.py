import unittest
import json
import sys
import os

# Add the backend directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app import app
from services.nlp_analysis import analyze_internship_text
from services.domain_check import validate_company_domain
from utils.pdf_parser import clean_extracted_text

class TestInternshipAnalysis(unittest.TestCase):
    def setUp(self):
        """Set up test fixtures"""
        self.app = app.test_client()
        self.app.testing = True

    def test_health_check(self):
        """Test the API health check endpoint"""
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'InternShield API is running')

    def test_analyze_endpoint_with_text(self):
        """Test the analyze endpoint with text content"""
        test_data = {
            'content': 'Amazing internship opportunity! Earn $500 per day working from home. No experience required. Just pay $200 registration fee to get started. Contact us at scam@gmail.com'
        }
        response = self.app.post(
            '/api/analyze',
            data=json.dumps(test_data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        
        # Should detect high risk due to upfront payment and other red flags
        self.assertGreater(data['risk_score'], 50)
        self.assertIn('red_flags', data)
        self.assertIsInstance(data['red_flags'], list)

    def test_analyze_endpoint_missing_content(self):
        """Test the analyze endpoint with missing content"""
        response = self.app.post(
            '/api/analyze',
            data=json.dumps({}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn('error', data)

class TestNLPAnalysis(unittest.TestCase):
    def test_analyze_suspicious_text(self):
        """Test NLP analysis with suspicious text"""
        suspicious_text = """
        Congratulations! You have been selected for our exclusive internship program.
        Earn $400 per day working from home with no experience required.
        Just send us $150 registration fee to secure your position.
        Limited spots available - act now!
        Contact: easymoney@gmail.com
        """
        
        result = analyze_internship_text(suspicious_text)
        
        self.assertIsInstance(result, dict)
        self.assertIn('risk_score', result)
        self.assertIn('risk_level', result)
        self.assertIn('red_flags', result)
        
        # Should be high risk
        self.assertGreater(result['risk_score'], 60)
        self.assertIn(result['risk_level'], ['high', 'medium'])
        self.assertGreater(len(result['red_flags']), 0)

    def test_analyze_legitimate_text(self):
        """Test NLP analysis with legitimate text"""
        legitimate_text = """
        Software Engineering Internship at TechCorp Inc.
        
        We are looking for motivated computer science students for a summer internship.
        This is a paid position with competitive compensation.
        Responsibilities include working on web applications and mobile development.
        
        Requirements:
        - Currently enrolled in CS program
        - Knowledge of Python or JavaScript
        - Strong problem-solving skills
        
        To apply, please send your resume to careers@techcorp.com
        """
        
        result = analyze_internship_text(legitimate_text)
        
        self.assertIsInstance(result, dict)
        self.assertIn('risk_score', result)
        self.assertIn('risk_level', result)
        
        # Should be low risk
        self.assertLess(result['risk_score'], 40)
        self.assertIn(result['risk_level'], ['low', 'very_low'])

class TestDomainValidation(unittest.TestCase):
    def test_validate_professional_domain(self):
        """Test validation of professional company domain"""
        result = validate_company_domain('careers@microsoft.com', 'Microsoft')
        
        self.assertIsInstance(result, dict)
        self.assertIn('is_valid', result)
        self.assertIn('confidence_score', result)
        self.assertIn('domain', result)
        self.assertEqual(result['domain'], 'microsoft.com')

    def test_validate_suspicious_domain(self):
        """Test validation of suspicious domain"""
        result = validate_company_domain('contact@gmail.com', 'Amazing Company')
        
        self.assertIsInstance(result, dict)
        self.assertIn('is_valid', result)
        self.assertIn('warnings', result)
        self.assertGreater(len(result['warnings']), 0)
        # Gmail should trigger warnings
        self.assertLess(result['confidence_score'], 50)

class TestPDFUtils(unittest.TestCase):
    def test_clean_extracted_text(self):
        """Test text cleaning functionality"""
        dirty_text = """
        
        
        Page 1
        
        Amazing Internship Opportunity
        
        
        Work from home and earn big money!
        
        2
        
        Contact us today!
        
        
        """
        
        cleaned = clean_extracted_text(dirty_text)
        
        self.assertIsInstance(cleaned, str)
        self.assertNotIn('Page 1', cleaned)
        self.assertNotIn('2', cleaned)  # Page number should be removed
        self.assertIn('Amazing Internship Opportunity', cleaned)
        self.assertIn('Work from home and earn big money!', cleaned)

class TestEndToEndScenarios(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_high_risk_posting(self):
        """Test complete analysis of high-risk posting"""
        high_risk_posting = {
            'content': """
            URGENT! Limited positions available for our work-from-home internship program.
            
            Earn $800/week with no experience required!
            
            Simple copy-paste work that anyone can do.
            Just send $99 training fee to get started immediately.
            
            100% legitimate opportunity - guaranteed income!
            
            Contact: quickcash123@hotmail.com
            Wire transfer preferred for faster processing.
            """
        }
        
        response = self.app.post(
            '/api/analyze',
            data=json.dumps(high_risk_posting),
            content_type='application/json'
        )
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        
        # Should be flagged as high risk
        self.assertEqual(data['risk_level'], 'high')
        self.assertGreater(data['risk_score'], 70)
        self.assertGreater(len(data['red_flags']), 3)
        
        # Check for specific red flags
        flag_types = [flag['type'] for flag in data['red_flags']]
        self.assertIn('upfront_payment', flag_types)
        self.assertIn('unrealistic_salary', flag_types)
        self.assertIn('urgency_pressure', flag_types)

    def test_legitimate_posting(self):
        """Test complete analysis of legitimate posting"""
        legitimate_posting = {
            'content': """
            Summer Software Development Internship - ABC Technologies
            
            About ABC Technologies:
            We are a leading software company specializing in enterprise solutions.
            
            Position: Software Development Intern
            Duration: 12 weeks (June - August)
            Location: San Francisco, CA (with remote work options)
            Compensation: $25/hour
            
            Responsibilities:
            - Assist in developing web applications using React and Node.js
            - Participate in code reviews and team meetings
            - Work on real projects that impact our customers
            
            Requirements:
            - Currently pursuing a degree in Computer Science or related field
            - Basic knowledge of JavaScript and web development
            - Strong communication and teamwork skills
            
            To apply:
            Please submit your resume and cover letter through our careers page
            or email internships@abctechnologies.com
            
            ABC Technologies is an equal opportunity employer.
            """
        }
        
        response = self.app.post(
            '/api/analyze',
            data=json.dumps(legitimate_posting),
            content_type='application/json'
        )
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        
        # Should be flagged as low risk
        self.assertIn(data['risk_level'], ['low', 'very_low'])
        self.assertLess(data['risk_score'], 30)
        self.assertLess(len(data['red_flags']), 2)

if __name__ == '__main__':
    # Create a test suite
    test_suite = unittest.TestLoader().loadTestsFromModule(sys.modules[__name__])
    
    # Run the tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    # Exit with appropriate code
    sys.exit(0 if result.wasSuccessful() else 1)