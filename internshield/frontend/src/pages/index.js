import React from 'react';

function Home() {
  return (
    <div style={{ 
      padding: '20px', 
      color: 'white', 
      position: 'relative', 
      zIndex: 10,
      minHeight: '100vh',
      display: 'flex',
      flexDirection: 'column',
      justifyContent: 'center',
      alignItems: 'center'
    }}>
      <h1 style={{ fontSize: '3rem', marginBottom: '2rem', textAlign: 'center' }}>
        🛡️ InternShield
      </h1>
      <p style={{ fontSize: '1.5rem', marginBottom: '2rem', textAlign: 'center', maxWidth: '600px' }}>
        Protect Yourself from Internship Scams with AI-Powered Analysis
      </p>
      <div style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap', justifyContent: 'center' }}>
        <a href="/analyze" style={{ textDecoration: 'none' }}>
          <button style={{ 
            padding: '15px 30px', 
            fontSize: '1.1rem',
            background: 'rgba(255,255,255,0.2)', 
            border: '2px solid rgba(255,255,255,0.3)',
            borderRadius: '50px',
            color: 'white', 
            cursor: 'pointer',
            backdropFilter: 'blur(10px)'
          }}>
            🔍 Start Analysis
          </button>
        </a>
        <button style={{ 
          padding: '15px 30px', 
          fontSize: '1.1rem',
          background: 'transparent', 
          border: '2px solid rgba(255,255,255,0.5)',
          borderRadius: '50px',
          color: 'white', 
          cursor: 'pointer'
        }}>
          📚 Learn More
        </button>
      </div>
    </div>
  );
}

export default Home;