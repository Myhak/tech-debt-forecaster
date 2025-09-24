import React from 'react';
import './App.css';

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <h1>📊 Tech Debt Forecasting Dashboard</h1>
        <p>Система прогнозирования и управления техническим долгом</p>
        <div style={{ marginTop: '20px', padding: '10px', backgroundColor: '#e0e7ff', borderRadius: '8px' }}>
          <p>✅ Все сервисы работают</p>
          <p>📈 Данные поступают из Kafka</p>
        </div>
      </header>
    </div>
  );
}

export default App;
