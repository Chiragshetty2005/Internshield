import React from 'react';
import { Card, Badge } from 'react-bootstrap';

function InternshipCard({ internship, onAnalyze }) {
  const getRiskBadgeVariant = (riskLevel) => {
    switch (riskLevel) {
      case 'high':
        return 'danger';
      case 'medium':
        return 'warning';
      case 'low':
        return 'success';
      case 'very_low':
        return 'info';
      default:
        return 'secondary';
    }
  };

  const formatRiskLevel = (riskLevel) => {
    return riskLevel.replace('_', ' ').toUpperCase();
  };

  return (
    <Card className="internship-card mb-3">
      <Card.Body>
        <div className="d-flex justify-content-between align-items-start mb-2">
          <Card.Title className="mb-0">
            {internship.title || 'Internship Posting'}
          </Card.Title>
          {internship.riskLevel && (
            <Badge bg={getRiskBadgeVariant(internship.riskLevel)}>
              {formatRiskLevel(internship.riskLevel)} Risk
            </Badge>
          )}
        </div>
        
        {internship.company && (
          <Card.Subtitle className="mb-2 text-muted">
            {internship.company}
          </Card.Subtitle>
        )}
        
        {internship.riskScore !== undefined && (
          <div className="mb-2">
            <small className="text-muted">Risk Score: </small>
            <span className={`fw-bold risk-${internship.riskLevel}`}>
              {internship.riskScore}/100
            </span>
          </div>
        )}
        
        {internship.description && (
          <Card.Text className="text-truncate">
            {internship.description}
          </Card.Text>
        )}
        
        {internship.redFlags && internship.redFlags.length > 0 && (
          <div className="mb-2">
            <small className="text-danger">
              🚩 {internship.redFlags.length} red flag(s) detected
            </small>
          </div>
        )}
        
        {internship.analysisDate && (
          <small className="text-muted">
            Analyzed: {new Date(internship.analysisDate).toLocaleDateString()}
          </small>
        )}
        
        {onAnalyze && (
          <div className="mt-3">
            <button 
              className="btn btn-primary btn-sm"
              onClick={() => onAnalyze(internship)}
            >
              View Analysis
            </button>
          </div>
        )}
      </Card.Body>
    </Card>
  );
}

export default InternshipCard;