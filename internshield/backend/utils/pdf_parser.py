import PyPDF2
import io
import logging
from typing import Union

def extract_text_from_pdf(pdf_file) -> str:
    """
    Extract text content from a PDF file
    
    Args:
        pdf_file: File object (from Flask request.files) or file path
    
    Returns:
        str: Extracted text content
    """
    try:
        text_content = ""
        
        # Handle file object from Flask upload
        if hasattr(pdf_file, 'read'):
            pdf_file.seek(0)  # Reset file pointer
            pdf_bytes = io.BytesIO(pdf_file.read())
            reader = PyPDF2.PdfReader(pdf_bytes)
        else:
            # Handle file path
            with open(pdf_file, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
        
        # Extract text from all pages
        for page_num in range(len(reader.pages)):
            page = reader.pages[page_num]
            text_content += page.extract_text() + "\n"
        
        # Clean up the extracted text
        text_content = clean_extracted_text(text_content)
        
        return text_content
    
    except Exception as e:
        logging.error(f"Error extracting text from PDF: {str(e)}")
        return ""

def clean_extracted_text(text: str) -> str:
    """
    Clean and normalize extracted text from PDF
    
    Args:
        text: Raw extracted text
    
    Returns:
        str: Cleaned text
    """
    if not text:
        return ""
    
    # Remove excessive whitespace
    import re
    text = re.sub(r'\s+', ' ', text)
    
    # Remove page numbers and headers/footers (simple heuristic)
    lines = text.split('\n')
    cleaned_lines = []
    
    for line in lines:
        line = line.strip()
        
        # Skip empty lines
        if not line:
            continue
        
        # Skip lines that are likely page numbers
        if re.match(r'^\d+$', line):
            continue
        
        # Skip very short lines (likely artifacts)
        if len(line) < 3:
            continue
        
        cleaned_lines.append(line)
    
    return '\n'.join(cleaned_lines)

def validate_pdf_file(pdf_file) -> tuple[bool, str]:
    """
    Validate if the uploaded file is a valid PDF
    
    Args:
        pdf_file: File object from Flask upload
    
    Returns:
        tuple: (is_valid, error_message)
    """
    try:
        # Check file extension
        if not pdf_file.filename.lower().endswith('.pdf'):
            return False, "File must be a PDF"
        
        # Check file size (limit to 10MB)
        pdf_file.seek(0, 2)  # Seek to end
        file_size = pdf_file.tell()
        pdf_file.seek(0)  # Reset to beginning
        
        if file_size > 10 * 1024 * 1024:  # 10MB limit
            return False, "File size too large (max 10MB)"
        
        if file_size == 0:
            return False, "File is empty"
        
        # Try to read the PDF to verify it's valid
        try:
            pdf_bytes = io.BytesIO(pdf_file.read())
            reader = PyPDF2.PdfReader(pdf_bytes)
            
            # Check if PDF has pages
            if len(reader.pages) == 0:
                return False, "PDF file contains no pages"
            
            # Reset file pointer for subsequent use
            pdf_file.seek(0)
            
            return True, "Valid PDF file"
        
        except Exception as e:
            return False, f"Invalid PDF file: {str(e)}"
    
    except Exception as e:
        logging.error(f"Error validating PDF: {str(e)}")
        return False, "Error validating PDF file"

def extract_metadata_from_pdf(pdf_file) -> dict:
    """
    Extract metadata from PDF file
    
    Args:
        pdf_file: File object or file path
    
    Returns:
        dict: PDF metadata
    """
    try:
        metadata = {}
        
        # Handle file object from Flask upload
        if hasattr(pdf_file, 'read'):
            pdf_file.seek(0)
            pdf_bytes = io.BytesIO(pdf_file.read())
            reader = PyPDF2.PdfReader(pdf_bytes)
        else:
            # Handle file path
            with open(pdf_file, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
        
        # Extract basic metadata
        metadata['num_pages'] = len(reader.pages)
        
        # Extract document info if available
        if reader.metadata:
            doc_info = reader.metadata
            metadata['title'] = doc_info.get('/Title', '')
            metadata['author'] = doc_info.get('/Author', '')
            metadata['subject'] = doc_info.get('/Subject', '')
            metadata['creator'] = doc_info.get('/Creator', '')
            metadata['producer'] = doc_info.get('/Producer', '')
            metadata['creation_date'] = doc_info.get('/CreationDate', '')
            metadata['modification_date'] = doc_info.get('/ModDate', '')
        
        return metadata
    
    except Exception as e:
        logging.error(f"Error extracting PDF metadata: {str(e)}")
        return {'error': str(e)}