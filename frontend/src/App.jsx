import React, { useState } from 'react';
import axios from 'axios';

function App() {
  const [topic, setTopic] = useState('');
  const [generatedContent, setGeneratedContent] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');

  const handleGenerate = async () => {
    console.log("--- Generate Content button clicked ---");

    if (!topic.trim()) {
      console.log("Validation failed: Topic is empty.");
      setError('Please enter a topic.');
      return;
    }

    setIsLoading(true);
    setError('');
    setGeneratedContent('');

    const requestData = {
      topic: topic,
    };

    const requestUrl = 'http://127.0.0.1:5001/generate'; // Corrected port for Claude backend

    console.log(`Sending POST request to: ${requestUrl}`);
    console.log("Request body:", JSON.stringify(requestData, null, 2));

    try {
      const response = await axios.post(requestUrl, requestData, {
        headers: {
          'Content-Type': 'application/json'
        }
      });
      
      console.log("--- Response received from server ---");
      console.log("Response status:", response.status);
      console.log("Response data:", response.data);

      if (response.data && response.data.generated_text) {
        setGeneratedContent(response.data.generated_text);
        console.log("Successfully set generated content.");
      } else {
        console.error("Error: Response data is missing 'generated_text'.", response.data);
        setError("Failed to generate content: The response from the server was invalid.");
      }

    } catch (err) {
      console.error("--- An error occurred during the API call ---");
      
      if (err.response) {
        // The request was made and the server responded with a status code
        // that falls out of the range of 2xx
        console.error("Error Response Data:", err.response.data);
        console.error("Error Response Status:", err.response.status);
        console.error("Error Response Headers:", err.response.headers);
        const errorMessage = err.response.data?.error || 'The server returned an error.';
        const errorDetails = err.response.data?.details ? `Details: ${err.response.data.details}` : '';
        setError(`Failed to generate content: ${errorMessage} ${errorDetails}`);
      } else if (err.request) {
        // The request was made but no response was received
        console.error("Error Request:", err.request);
        setError("Failed to generate content: No response from the server. Is the backend running on port 5001?");
      } else {
        // Something happened in setting up the request that triggered an Error
        console.error('Error Message:', err.message);
        setError(`Failed to generate content: An unexpected error occurred. ${err.message}`);
      }
      
      console.error("Full error object:", err);

    } finally {
      setIsLoading(false);
      console.log("--- Generate Content process finished ---");
    }
  };

  return (
    <div className="App">
      <h1>AI Writing Style Mimic</h1>
      <p className="subtitle">Enter a topic, and the AI will write about it in your unique style.</p>

      <textarea
        className="topic-input"
        value={topic}
        onChange={(e) => setTopic(e.target.value)}
        placeholder="Enter your topic here..."
        rows="3"
      />
      <button 
        className="generate-button" 
        onClick={handleGenerate} 
        disabled={isLoading}
      >
        {isLoading ? 'Generating...' : 'Generate Content'}
      </button>

      {error && <div className="error-banner">{error}</div>}

      {isLoading && <div className="loading-spinner">Mimicking your style... Please wait.</div>}

      {generatedContent && (
        <div className="output-container">
          <h2>Generated Content:</h2>
          <div className="output-viewer">
            {generatedContent}
          </div>
        </div>
      )}
    </div>
  );
}

export default App;
