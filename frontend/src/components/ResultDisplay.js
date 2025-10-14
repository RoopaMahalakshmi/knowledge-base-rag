import React from 'react';
import './ResultDisplay.css';

const ResultDisplay = ({ result, isLoading }) => {
  if (isLoading) {
    return (
      <div className="result-display loading">
        <div className="loading-spinner"></div>
        <p>Searching through documents...</p>
      </div>
    );
  }

  if (!result) {
    return (
      <div className="result-display empty">
        <p>Enter a question to search through your documents</p>
      </div>
    );
  }

  if (result.error) {
    return (
      <div className="result-display error">
        <h3>Error</h3>
        <p>{result.error}</p>
      </div>
    );
  }

  return (
    <div className="result-display">
      <div className="answer-section">
        <h3>Answer</h3>
        <div className="answer-text">
          {result.answer}
        </div>
        {result.confidence && (
          <div className="confidence">
            Confidence: {(result.confidence * 100).toFixed(1)}%
          </div>
        )}
      </div>

      {result.sources && result.sources.length > 0 && (
        <div className="sources-section">
          <h4>Sources</h4>
          <div className="sources-list">
            {result.sources.map((source, index) => (
              <div key={index} className="source-item">
                <div className="source-header">
                  <span className="source-file">{source.file}</span>
                  <span className="source-score">
                    Relevance: {(source.relevance_score * 100).toFixed(1)}%
                  </span>
                </div>
                <p className="source-excerpt">{source.excerpt}</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default ResultDisplay;