# AI Writing Style Mimic Web App

This project is a web application that analyzes a writer's style from a sample article and generates new content on any topic in that same style.

## Project Structure

```
/mimic
|-- /backend
|   |-- /style_sample
|   |   `-- user_article.txt  <-- IMPORTANT: Place your writing sample here!
|   |-- app.py                # Flask server
|   |-- requirements.txt      # Python dependencies
|   `-- .env.example          # Example for environment variables
|-- /frontend
|   |-- /public
|   |   `-- index.html
|   |-- /src
|   |   |-- App.jsx             # Main React component
|   |   |-- index.css           # Styles
|   |   `-- index.js            # React entry point
|   `-- package.json          # Node.js dependencies
`-- README.md
```

## How to Run the Application

### Prerequisites

- Python 3.7+
- Node.js and npm
- An OpenAI API Key

### Step 1: Set Up Your Writing Style

1.  Open `backend/style_sample/user_article.txt`.
2.  Replace the placeholder content with a sample of your own writing (or the style you want to mimic). The more text you provide, the better the style analysis will be.

### Step 2: Configure the Backend

1.  **Navigate to the backend directory:**
    ```bash
    cd backend
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install Python dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up your environment variables:**
    -   Create a new file named `.env` in the `backend` directory.
    -   Copy the content from `.env.example` into it.
    -   Add your OpenAI API key to the `.env` file:
        ```
        OPENAI_API_KEY=sk-YourSecretApiKeyHere
        ```

5.  **Run the backend server:**
    ```bash
    python app.py
    ```
    The backend will start on `http://127.0.0.1:5000`. When it starts, it will automatically analyze your `user_article.txt`.

### Step 3: Configure and Run the Frontend

1.  **Open a new terminal**.

2.  **Navigate to the frontend directory:**
    ```bash
    cd frontend
    ```

3.  **Install Node.js dependencies:**
    ```bash
    npm install
    ```

4.  **Run the frontend application:**
    ```bash
    npm start
    ```
    The frontend will start and open in your browser at `http://localhost:3000`.

### Step 4: Use the App

1.  Open your browser to `http://localhost:3000`.
2.  Enter a topic in the text box.
3.  Click "Generate Content".
4.  The newly generated text, in the style of your sample article, will appear below.
