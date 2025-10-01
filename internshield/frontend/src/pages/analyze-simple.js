import React, { useState } from 'react';

function Analyze() {
  const [text, setText] = useState('');

  return (
    <div style={{ padding: '50px', color: 'white' }}>
      <h1>Analyze Page</h1>
      <p>This is the analyze page.</p>
    </div>
  );
}

export default Analyze;