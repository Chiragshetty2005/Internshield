import React from 'react';

function TestComponent() {
  return (
    <div style={{ 
      padding: '20px', 
      backgroundColor: 'white', 
      color: 'black',
      minHeight: '100vh'
    }}>
      <h1>Test Component</h1>
      <p>If you can see this, React is working!</p>
    </div>
  );
}

export default TestComponent;