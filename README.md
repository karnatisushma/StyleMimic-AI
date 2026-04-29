# StyleMimic AI

An intelligent web application that analyzes a writer's unique style from sample content and generates new articles on any topic in that same style. Powered by advanced AI models (OpenAI GPT-4.5 or Anthropic Claude).

## Features

- **Style Analysis**: Automatically analyzes writing style from sample text including tone, sentence structure, word choice, rhetorical devices, and formatting
- **Content Generation**: Generates 300-500 word pieces in the analyzed style on any topic
- **Dual AI Support**: Choose between OpenAI GPT-4.5 or Anthropic Claude Sonnet 4
- **Real-time Processing**: Fast style analysis and content generation
- **Simple Interface**: Clean, intuitive React-based frontend
- **Detailed Logging**: Comprehensive error handling and logging for debugging

## Project Structure

```
/mimic
|-- /backend
|   |-- /style_sample
|   |   |-- linkedin_posts.txt  <-- IMPORTANT: Place your writing sample here!
|   |   `-- user_article.txt     # Alternative sample file
|   |-- app.py                   # Flask server (OpenAI backend)
|   |-- app_claude.py            # Flask server (Anthropic/Claude backend)
|   |-- requirements.txt         # Python dependencies
|   |-- venv/                    # Python virtual environment (created during setup)
|   `-- .env                     # Environment variables (create this file)
|-- /frontend
|   |-- /public
|   |   `-- index.html
|   |-- /src
|   |   |-- App.jsx              # Main React component
|   |   |-- index.css            # Styles
|   |   `-- index.js             # React entry point
|   |-- package.json             # Node.js dependencies
|   `-- node_modules/            # Node dependencies (created during setup)
`-- README.md
```

## Architecture Overview

### Backend (Flask + Python)

The backend provides two implementation options:

**app.py (OpenAI Backend)**
- Uses OpenAI GPT-4.5-preview-2025-02-27 model
- Runs on port 5000
- Requires `OPENAI_API_KEY` in .env file

**app_claude.py (Anthropic Backend)**
- Uses Anthropic Claude Sonnet 4 (claude-sonnet-4-20250514) model
- Runs on port 5001 (to avoid conflicts)
- Requires `ANTHROPIC_API_KEY` in .env file
- Includes enhanced logging and error handling

**Backend Flow:**
1. On startup, loads `style_sample/linkedin_posts.txt`
2. Sends text to AI model for style analysis
3. Stores style profile in global variable
4. Exposes `/generate` POST endpoint
5. Receives topic from frontend, generates content using stored style profile

### Frontend (React)

**Frontend Flow:**
1. User enters topic in textarea
2. Sends POST request to backend (currently configured for Claude backend on port 5001)
3. Displays generated content or error messages
4. Includes comprehensive console logging for debugging

## How to Run the Application

### Prerequisites

- Python 3.7+
- Node.js and npm
- OpenAI API Key OR Anthropic API Key (or both)

### Step 1: Set Up Your Writing Style

1. Open `backend/style_sample/linkedin_posts.txt`
2. Replace the placeholder content with a sample of your own writing (or the style you want to mimic)
3. The more text you provide, the better the style analysis will be
4. You can also use `user_article.txt` - just update the file path in the backend code

### Step 2: Configure the Backend

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Linux/Mac:
   source venv/bin/activate
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your environment variables:**
   - Create a new file named `.env` in the `backend` directory
   - Add your API key(s) to the `.env` file:

   **For OpenAI (if using app.py):**
   ```
   OPENAI_API_KEY=sk-YourOpenAIApiKeyHere
   ```

   **For Anthropic (if using app_claude.py):**
   ```
   ANTHROPIC_API_KEY=sk-ant-YourAnthropicApiKeyHere
   ```

5. **Run the backend server:**

   **Option A - OpenAI Backend (port 5000):**
   ```bash
   python app.py
   ```

   **Option B - Anthropic/Claude Backend (port 5001):**
   ```bash
   python app_claude.py
   ```

   The backend will start and automatically analyze your writing sample. You'll see the style profile printed to the console.

### Step 3: Configure and Run the Frontend

1. **Open a new terminal**

2. **Navigate to the frontend directory:**
   ```bash
   cd frontend
   ```

3. **Install Node.js dependencies:**
   ```bash
   npm install
   ```

4. **Run the frontend application:**
   ```bash
   npm start
   ```

   The frontend will start and open in your browser at `http://localhost:3000`

### Step 4: Use the App

1. Open your browser to `http://localhost:3000`
2. Enter a topic in the text box (e.g., "The future of remote work")
3. Click "Generate Content"
4. The newly generated text, in the style of your sample article, will appear below

## Switching Between Backends

The frontend is currently configured to use the Claude backend (port 5001). To switch to the OpenAI backend:

1. In `frontend/src/App.jsx`, change line 27 from:
   ```javascript
   const requestUrl = 'http://127.0.0.1:5001/generate';
   ```
   to:
   ```javascript
   const requestUrl = 'http://127.0.0.1:5000/generate';
   ```

2. Run the appropriate backend script (`app.py` for OpenAI, `app_claude.py` for Claude)

## Troubleshooting

### Backend Issues

**"Style profile is not available" error:**
- Ensure `style_sample/linkedin_posts.txt` exists and contains text
- Check that your API key is correctly set in the `.env` file
- Verify the backend is running and has completed style analysis on startup

**API Key errors:**
- Double-check your API key in the `.env` file
- Ensure the API key has sufficient credits/usage
- For Anthropic, make sure you're not using the hardcoded key in `app_claude.py` (security risk)

### Frontend Issues

**"No response from the server" error:**
- Ensure the backend is running
- Check that the port in `App.jsx` matches the backend port (5000 for OpenAI, 5001 for Claude)
- Verify CORS is enabled in the backend (it is by default)

**Connection refused:**
- Make sure both backend and frontend are running in separate terminals
- Check that no other application is using ports 5000/5001 or 3000

### General Issues

**Virtual environment not activating:**
- On Windows: Use `venv\Scripts\activate.bat`
- On Linux/Mac: Use `source venv/bin/activate`

**Module not found errors:**
- Ensure you've activated the virtual environment before installing dependencies
- Run `pip install -r requirements.txt` again

## API Models Used

- **OpenAI**: gpt-4.5-preview-2025-02-27
- **Anthropic**: claude-sonnet-4-20250514

Both models use temperature settings:
- Style analysis: 0.2 (low temperature for analytical tasks)
- Content generation: 0.7 (higher temperature for creative tasks)

## Security Notes

⚠️ **Important**: The `app_claude.py` file currently contains a hardcoded API key for demonstration purposes. For production use:
1. Remove the hardcoded key from line 17
2. Use the `ANTHROPIC_API_KEY` environment variable instead
3. Never commit API keys to version control
4. Add `.env` to your `.gitignore` file

## Future Enhancements

- Support for multiple style samples
- Style profile comparison and visualization
- Export generated content to different formats
- User authentication and saved style profiles
- Batch content generation
- Style fine-tuning controls
