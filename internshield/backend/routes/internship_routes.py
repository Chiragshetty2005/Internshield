from flask import Blueprint, request, jsonify
from services.nlp_analysis import analyze_internship_text
from services.domain_check import validate_company_domain
from utils.pdf_parser import extract_text_from_pdf
from models.company import Company
import logging

internship_bp = Blueprint('internship', __name__)

@internship_bp.route('/analyze', methods=['POST'])
def analyze_internship():
    """
    Analyze an internship posting for potential red flags
    Accepts either text content or PDF file upload
    """
    try:
        data = request.get_json() if request.is_json else {}
        
        # Handle PDF file upload
        if 'file' in request.files:
            file = request.files['file']
            if file.filename.endswith('.pdf'):
                text_content = extract_text_from_pdf(file)
            else:
                return jsonify({'error': 'Only PDF files are supported'}), 400
        
        # Handle text content or URL
        elif 'content' in data:
            text_content = data['content']
        elif 'url' in data:
            # TODO: Implement web scraping for job posting URLs
            return jsonify({'error': 'URL analysis not yet implemented'}), 501
        else:
            return jsonify({'error': 'No content provided for analysis'}), 400
        
        # Analyze the text content
        analysis_result = analyze_internship_text(text_content)
        
        # Extract company information for domain validation
        company_name = analysis_result.get('company_name', '')
        company_email = analysis_result.get('company_email', '')
        
        # Validate company domain if email is provided
        domain_validation = None
        if company_email:
            domain_validation = validate_company_domain(company_email, company_name)
        
        # Compile final result
        result = {
            'risk_score': analysis_result['risk_score'],
            'risk_level': analysis_result['risk_level'],
            'red_flags': analysis_result['red_flags'],
            'company_info': {
                'name': company_name,
                'email': company_email,
                'domain_validation': domain_validation
            },
            'recommendations': analysis_result['recommendations']
        }
        
        return jsonify(result)
    
    except Exception as e:
        logging.error(f"Error analyzing internship: {str(e)}")
        return jsonify({'error': 'Failed to analyze internship posting'}), 500

@internship_bp.route('/report', methods=['POST'])
def report_suspicious_posting():
    """
    Allow users to report suspicious internship postings
    """
    try:
        data = request.get_json()
        
        # TODO: Implement reporting functionality
        # This would save the report to database and potentially flag the company
        
        return jsonify({'message': 'Report submitted successfully', 'report_id': 'temp123'})
    
    except Exception as e:
        logging.error(f"Error submitting report: {str(e)}")
        return jsonify({'error': 'Failed to submit report'}), 500

@internship_bp.route('/companies/<company_name>', methods=['GET'])
def get_company_info(company_name):
    """
    Get information about a specific company
    """
    try:
        company = Company.get_by_name(company_name)
        if company:
            return jsonify(company.to_dict())
        else:
            return jsonify({'error': 'Company not found'}), 404
    
    except Exception as e:
        logging.error(f"Error fetching company info: {str(e)}")
        return jsonify({'error': 'Failed to fetch company information'}), 500