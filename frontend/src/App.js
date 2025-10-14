import React, { useState } from 'react';
import './App.css';
import FileUpload from './components/FileUpload';
import SearchBar from './components/SearchBar';
import ResultDisplay from './components/ResultDisplay';

function App() {
  const [searchResult, setSearchResult] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [uploadStatus, setUploadStatus] = useState('');

  const handleSearch = async (query) => {
    if (!query.trim()) return;
    
    setIsLoading(true);
    setSearchResult(null);
    
    try {
      const response = await fetch('http://localhost:5000/api/search', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query }),
      });
      
      const data = await response.json();
      setSearchResult(data);
    } catch (error) {
      console.error('Search error:', error);
      setSearchResult({
        error: 'Failed to get search results. Make sure the backend is running.'
      });
    } finally {
      setIsLoading(false);
    }
  };

  const handleFileUpload = async (files) => {
    const formData = new FormData();
    Array.from(files).forEach(file => {
      formData.append('files', file);
    });

    try {
      setUploadStatus('Uploading...');
      const response = await fetch('http://localhost:5000/api/upload', {
        method: 'POST',
        body: formData,
      });
      
      const data = await response.json();
      if (response.ok) {
        setUploadStatus(`Success: ${data.message}`);
      } else {
        setUploadStatus(`Error: ${data.error}`);
      }
    } catch (error) {
      console.error('Upload error:', error);
      setUploadStatus('Upload failed. Make sure the backend is running.');
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>Knowledge Base Search Engine</h1>
        <p>Upload documents and ask questions using AI-powered search</p>
      </header>
      
      <div className="App-container">
        <div className="upload-section">
          <FileUpload onFileUpload={handleFileUpload} />
          {uploadStatus && (
            <div className={`upload-status ${uploadStatus.includes('Error') ? 'error' : 'success'}`}>
              {uploadStatus}
            </div>
          )}
        </div>
        
        <div className="search-section">
          <SearchBar onSearch={handleSearch} isLoading={isLoading} />
        </div>
        
        <div className="results-section">
          <ResultDisplay result={searchResult} isLoading={isLoading} />
        </div>
      </div>
    </div>
  );
}

export default App;