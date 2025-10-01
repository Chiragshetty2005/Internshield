import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import './App.css';

// Import pages
import Home from './pages/index';
import Analyze from './pages/analyze';
import Results from './pages/results';

function App() {
  return (
    <Router>
      <div className="App">
        <nav style={{ 
          padding: '20px', 
          background: 'rgba(255,255,255,0.1)', 
          backdropFilter: 'blur(10px)',
          position: 'fixed',
          top: 0,
          left: 0,
          right: 0,
          zIndex: 1000
        }}>
          <a href="/" style={{ color: 'white', textDecoration: 'none', fontSize: '1.5rem', fontWeight: 'bold' }}>
            🛡️ InternShield
          </a>
        </nav>
        
        <main style={{ paddingTop: '80px' }}>
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/analyze" element={<Analyze />} />
            <Route path="/results" element={<Results />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;