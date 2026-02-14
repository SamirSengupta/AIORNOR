import React, { useState, useRef, useEffect } from 'react';
import './index.css';

function App() {
  const [text, setText] = useState('');
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const inputRef = useRef(null);

  useEffect(() => {
    if (inputRef.current) {
      inputRef.current.focus();
    }
  }, []);

  const handlePredict = async () => {
    if (!text.trim()) return;

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await fetch('http://localhost:5000/api/detect', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text }),
      });

      if (!response.ok) {
        throw new Error('Failed to fetch prediction');
      }

      const data = await response.json();
      setResult(data);
      setHistory(prev => [data, ...prev].slice(0, 5)); // Keep last 5
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleClear = () => {
    setText('');
    setResult(null);
    setError(null);
    if (inputRef.current) inputRef.current.focus();
  };

  // Calculate gauge rotation based on perplexity
  // Max PPL likely ~150 for this gauge, Min 0.
  // 0-30 (AI): 0-20%
  // 30-60 (Minimal): 20-40%
  // 60-100 (Partial): 40-70%
  // 100+ (Human): 70-100%
  const getGaugeRotation = (ppl) => {
    if (ppl === undefined) return -90;
    let percentage = 0;
    if (ppl < 30) percentage = (ppl / 30) * 20;
    else if (ppl < 60) percentage = 20 + ((ppl - 30) / 30) * 20;
    else if (ppl < 100) percentage = 40 + ((ppl - 60) / 40) * 30;
    else percentage = 70 + (Math.min(ppl - 100, 100) / 100) * 30;

    return Math.min(Math.max(percentage, 0), 100) * 1.8 - 90;
  };

  return (
    <div className="nebula-container">
      <div className="orb orb-1"></div>
      <div className="orb orb-2"></div>

      <div className="content-wrapper">
        <header className="app-header">
          <h1 className="logo">AIORNOR</h1>
          <div className="badge">v1.1 Robust</div>
        </header>

        <main className="main-panel">
          <div className="input-section">
            <textarea
              ref={inputRef}
              className="nebula-input"
              placeholder="Enter text to analyze..."
              value={text}
              onChange={(e) => setText(e.target.value)}
              spellCheck="false"
            />
            <div className="btn-group">
              <button
                className="clear-btn"
                onClick={handleClear}
                disabled={loading || !text}
              >
                Clear
              </button>
              <button
                className={`analyze-btn ${loading ? 'pulsing' : ''}`}
                onClick={handlePredict}
                disabled={loading || !text.trim()}
              >
                {loading ? 'Scanning Neural Patterns...' : 'Analyze Text'}
              </button>
            </div>
          </div>

          <div className={`result-section ${result ? 'active' : ''}`}>
            {error && <div className="error-card">{error}</div>}

            {result && (
              <div className="analysis-card">
                <div className="result-header">
                  <span className="label-title">Request ID: {result.req_id}</span>
                  <h2 className="detection-label" style={{ color: result.color }}>
                    {result.label}
                  </h2>
                </div>

                <div className="gauge-container">
                  <div className="gauge-bg"></div>
                  <div
                    className="gauge-needle"
                    style={{ transform: `rotate(${getGaugeRotation(result.perplexity)}deg)` }}
                  ></div>
                  <div className="gauge-labels">
                    <span>AI</span>
                    <span>Human</span>
                  </div>
                </div>

                <div className="metrics-grid">
                  <div className="metric-box">
                    <span className="metric-val">{result.perplexity !== undefined ? result.perplexity.toFixed(4) : 'N/A'}</span>
                    <span className="metric-name">Perplexity Score</span>
                  </div>
                  <div className="metric-box">
                    <span className="metric-desc">{result.description}</span>
                  </div>
                </div>
              </div>
            )}

            {!result && !loading && !error && (
              <div className="placeholder-state">
                <p>Analyze text to see neural complexity patterns.</p>
                {history.length > 0 && (
                  <div className="recent-history">
                    <h3>Recently Scanned:</h3>
                    <ul>
                      {history.map((h, i) => (
                        <li key={i} style={{ color: h.color }}>
                          {h.label} ({h.perplexity.toFixed(2)})
                        </li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>
            )}
          </div>
        </main>
      </div>
    </div>
  );
}

export default App;
