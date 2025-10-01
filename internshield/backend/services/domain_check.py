import re
import dns.resolver
import whois
import requests
from urllib.parse import urlparse
import logging

def validate_company_domain(email, company_name=None):
    """
    Validate if a company email domain is legitimate
    Returns validation result with confidence score
    """
    try:
        # Extract domain from email
        domain = email.split('@')[1] if '@' in email else email
        
        validation_result = {
            'domain': domain,
            'is_valid': False,
            'confidence_score': 0,
            'checks': {
                'mx_record': False,
                'website_accessible': False,
                'whois_info': False,
                'common_patterns': True,
                'suspicious_patterns': False
            },
            'warnings': []
        }
        
        # Check for suspicious domain patterns
        suspicious_patterns = [
            r'gmail\.com$',
            r'yahoo\.com$',
            r'hotmail\.com$',
            r'outlook\.com$',
            r'\d+\w+\.com$',  # domains with numbers
            r'.+-.+-.+\.com$',  # multiple hyphens
            r'.{20,}\.com$',  # very long domains
        ]
        
        for pattern in suspicious_patterns:
            if re.search(pattern, domain, re.IGNORECASE):
                validation_result['checks']['suspicious_patterns'] = True
                validation_result['warnings'].append(f"Domain uses suspicious pattern: {pattern}")
                break
        
        # Check MX record (email capability)
        try:
            mx_records = dns.resolver.resolve(domain, 'MX')
            if mx_records:
                validation_result['checks']['mx_record'] = True
                validation_result['confidence_score'] += 25
        except Exception as e:
            validation_result['warnings'].append("No MX record found - domain may not accept emails")
        
        # Check if website is accessible
        try:
            response = requests.get(f"http://{domain}", timeout=10, allow_redirects=True)
            if response.status_code == 200:
                validation_result['checks']['website_accessible'] = True
                validation_result['confidence_score'] += 25
        except Exception as e:
            try:
                # Try HTTPS
                response = requests.get(f"https://{domain}", timeout=10, allow_redirects=True)
                if response.status_code == 200:
                    validation_result['checks']['website_accessible'] = True
                    validation_result['confidence_score'] += 25
            except Exception:
                validation_result['warnings'].append("Company website is not accessible")
        
        # Check WHOIS information
        try:
            domain_info = whois.whois(domain)
            if domain_info and domain_info.creation_date:
                validation_result['checks']['whois_info'] = True
                validation_result['confidence_score'] += 20
                
                # Check domain age (newer domains might be more suspicious)
                if hasattr(domain_info, 'creation_date') and domain_info.creation_date:
                    creation_date = domain_info.creation_date
                    if isinstance(creation_date, list):
                        creation_date = creation_date[0]
                    
                    from datetime import datetime, timedelta
                    if datetime.now() - creation_date < timedelta(days=30):
                        validation_result['warnings'].append("Domain is very new (less than 30 days old)")
                        validation_result['confidence_score'] -= 10
                    elif datetime.now() - creation_date < timedelta(days=90):
                        validation_result['warnings'].append("Domain is relatively new (less than 90 days old)")
                        validation_result['confidence_score'] -= 5
        except Exception as e:
            validation_result['warnings'].append("Could not retrieve domain registration information")
        
        # Check for common free email providers
        free_providers = [
            'gmail.com', 'yahoo.com', 'hotmail.com', 'outlook.com',
            'aol.com', 'icloud.com', 'mail.com', 'yandex.com'
        ]
        
        if domain.lower() in free_providers:
            validation_result['checks']['common_patterns'] = False
            validation_result['warnings'].append("Company is using a free email provider")
            validation_result['confidence_score'] -= 30
        
        # Adjust confidence based on suspicious patterns
        if validation_result['checks']['suspicious_patterns']:
            validation_result['confidence_score'] -= 20
        
        # Final validation decision
        validation_result['confidence_score'] = max(0, min(100, validation_result['confidence_score']))
        validation_result['is_valid'] = validation_result['confidence_score'] >= 50
        
        return validation_result
    
    except Exception as e:
        logging.error(f"Error validating domain {email}: {str(e)}")
        return {
            'domain': email,
            'is_valid': False,
            'confidence_score': 0,
            'checks': {},
            'warnings': ['Could not validate domain due to technical error']
        }

def check_company_reputation(company_name, domain=None):
    """
    Check company reputation from various sources
    This is a placeholder for more advanced reputation checking
    """
    reputation_info = {
        'company_name': company_name,
        'domain': domain,
        'reputation_score': 50,  # Neutral score
        'sources_checked': [],
        'positive_indicators': [],
        'negative_indicators': [],
        'overall_assessment': 'unknown'
    }
    
    # TODO: Implement checks against:
    # - Better Business Bureau (BBB)
    # - Glassdoor reviews
    # - LinkedIn company pages
    # - Government business registries
    # - Scam reporting websites
    
    # Placeholder logic
    if company_name:
        reputation_info['sources_checked'].append('basic_name_check')
        
        # Check for common scam company patterns
        scam_patterns = [
            r'quick.*cash.*company',
            r'easy.*money.*inc',
            r'home.*work.*solutions',
            r'financial.*freedom.*corp'
        ]
        
        for pattern in scam_patterns:
            if re.search(pattern, company_name, re.IGNORECASE):
                reputation_info['negative_indicators'].append(f"Company name matches suspicious pattern")
                reputation_info['reputation_score'] -= 20
                break
    
    # Determine overall assessment
    if reputation_info['reputation_score'] >= 70:
        reputation_info['overall_assessment'] = 'positive'
    elif reputation_info['reputation_score'] <= 30:
        reputation_info['overall_assessment'] = 'negative'
    else:
        reputation_info['overall_assessment'] = 'neutral'
    
    return reputation_info