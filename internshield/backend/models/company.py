from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text, Float, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os

Base = declarative_base()

class Company(Base):
    __tablename__ = 'companies'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    domain = Column(String(255))
    email = Column(String(255))
    website = Column(String(500))
    reputation_score = Column(Float, default=0.0)
    is_verified = Column(Boolean, default=False)
    is_flagged = Column(Boolean, default=False)
    report_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __init__(self, name, domain=None, email=None, website=None):
        self.name = name
        self.domain = domain
        self.email = email
        self.website = website
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'domain': self.domain,
            'email': self.email,
            'website': self.website,
            'reputation_score': self.reputation_score,
            'is_verified': self.is_verified,
            'is_flagged': self.is_flagged,
            'report_count': self.report_count,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @classmethod
    def get_by_name(cls, name):
        """Get company by name"""
        # TODO: Implement database session management
        # This is a placeholder implementation
        return None
    
    @classmethod
    def get_by_domain(cls, domain):
        """Get company by domain"""
        # TODO: Implement database session management
        # This is a placeholder implementation
        return None
    
    def save(self):
        """Save company to database"""
        # TODO: Implement database session management
        # This is a placeholder implementation
        pass

class InternshipReport(Base):
    __tablename__ = 'internship_reports'
    
    id = Column(Integer, primary_key=True)
    company_name = Column(String(255), nullable=False)
    company_email = Column(String(255))
    posting_url = Column(String(500))
    posting_content = Column(Text)
    risk_score = Column(Float)
    risk_level = Column(String(50))
    red_flags = Column(Text)  # JSON string of red flags
    reporter_ip = Column(String(45))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __init__(self, company_name, company_email=None, posting_url=None, 
                 posting_content=None, risk_score=None, risk_level=None, 
                 red_flags=None, reporter_ip=None):
        self.company_name = company_name
        self.company_email = company_email
        self.posting_url = posting_url
        self.posting_content = posting_content
        self.risk_score = risk_score
        self.risk_level = risk_level
        self.red_flags = red_flags
        self.reporter_ip = reporter_ip
    
    def to_dict(self):
        return {
            'id': self.id,
            'company_name': self.company_name,
            'company_email': self.company_email,
            'posting_url': self.posting_url,
            'risk_score': self.risk_score,
            'risk_level': self.risk_level,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }