import React from 'react';

function Results({ results, loading }) {
  if (loading) {
    return (
      <div className="results-container glass-card animate-slide-up">
        <div className="loading-spinner">
          <div className="modern-spinner"></div>
          <h4 className="gradient-text">Analyzing Content...</h4>
          <p className="text-muted">Our AI is processing your text for security insights</p>
        </div>
        <div className="progress-bar">
          <div className="progress-fill"></div>
        </div>
      </div>
    );
  }

  if (!results) return null;

  const getScoreColor = (score) => {
    if (score >= 80) return 'success';
    if (score >= 60) return 'warning';
    return 'danger';
  };

  const getRiskBadge = (risk) => {
    const badges = {
      'High': 'badge-danger',
      'Medium': 'badge-warning', 
      'Low': 'badge-success'
    };
    return badges[risk] || 'badge-secondary';
  };

  return (
    <div className="results-container animate-slide-up">
      {/* Overall Score Card */}
      <div className="glass-card mb-4">
        <div className="card-header-modern">
          <h3 className="gradient-text mb-0">Analysis Results</h3>
          <span className={`score-badge ${getScoreColor(results.overall_score)}`}>
            {results.overall_score}/100
          </span>
        </div>
        <div className="score-visualization">
          <div className="score-circle">
            <svg className="score-svg" viewBox="0 0 100 100">
              <circle
                cx="50"
                cy="50"
                r="40"
                fill="none"
                stroke="var(--glass-border)"
                strokeWidth="8"
              />
              <circle
                cx="50"
                cy="50"
                r="40"
                fill="none"
                stroke="var(--primary-gradient-start)"
                strokeWidth="8"
                strokeDasharray={`${(results.overall_score / 100) * 251.2} 251.2`}
                strokeLinecap="round"
                transform="rotate(-90 50 50)"
                className="score-progress"
              />
            </svg>
            <div className="score-text">
              <span className="score-number">{results.overall_score}</span>
              <span className="score-label">Security Score</span>
            </div>
          </div>
        </div>
      </div>

      {/* Company Information */}
      <div className="glass-card mb-4">
        <div className="card-header-modern">
          <h4 className="gradient-text">Company Information</h4>
        </div>
        <div className="company-details">
          <div className="detail-item">
            <span className="detail-label">Company Name:</span>
            <span className="detail-value">{results.company_name || 'Not detected'}</span>
          </div>
          <div className="detail-item">
            <span className="detail-label">Website:</span>
            <span className="detail-value">{results.website || 'Not provided'}</span>
          </div>
          <div className="detail-item">
            <span className="detail-label">Industry:</span>
            <span className="detail-value">{results.industry || 'Technology'}</span>
          </div>
        </div>
      </div>

      {/* Risk Assessment */}
      <div className="glass-card mb-4">
        <div className="card-header-modern">
          <h4 className="gradient-text">Risk Assessment</h4>
          <span className={`badge ${getRiskBadge(results.risk_level)}`}>
            {results.risk_level} Risk
          </span>
        </div>
        <div className="risk-details">
          {results.red_flags && results.red_flags.length > 0 && (
            <div className="alert-modern alert-danger">
              <h6>🚨 Red Flags Detected</h6>
              <ul>
                {results.red_flags.map((flag, index) => (
                  <li key={index}>{flag}</li>
                ))}
              </ul>
            </div>
          )}
          
          {results.warning_signs && results.warning_signs.length > 0 && (
            <div className="alert-modern alert-warning">
              <h6>⚠️ Warning Signs</h6>
              <ul>
                {results.warning_signs.map((warning, index) => (
                  <li key={index}>{warning}</li>
                ))}
              </ul>
            </div>
          )}

          {results.positive_indicators && results.positive_indicators.length > 0 && (
            <div className="alert-modern alert-success">
              <h6>✅ Positive Indicators</h6>
              <ul>
                {results.positive_indicators.map((indicator, index) => (
                  <li key={index}>{indicator}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      </div>

      {/* Recommendations */}
      <div className="glass-card mb-4">
        <div className="card-header-modern">
          <h4 className="gradient-text">Recommendations</h4>
        </div>
        <div className="recommendations">
          {results.recommendations && results.recommendations.length > 0 ? (
            results.recommendations.map((rec, index) => (
              <div key={index} className="recommendation-item">
                <div className="recommendation-icon">💡</div>
                <div className="recommendation-text">{rec}</div>
              </div>
            ))
          ) : (
            <p className="text-muted">No specific recommendations at this time.</p>
          )}
        </div>
      </div>

      {/* Action Buttons */}
      <div className="action-buttons">
        <button className="btn-modern btn-primary" onClick={() => window.print()}>
          📄 Export Report
        </button>
        <button className="btn-modern btn-secondary" onClick={() => window.location.reload()}>
          🔄 Analyze Another
        </button>
      </div>
    </div>
  );
}

export default Results;