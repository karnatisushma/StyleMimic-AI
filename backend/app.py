import os
import openai
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing

# Configure OpenAI API key
openai.api_key = os.getenv("OPENAI_API_KEY")

# Global variable to store the style profile
STYLE_PROFILE = None

def analyze_writing_style(text):
    """Analyzes the writing style of the given text using an LLM."""
    try:
        prompt = f"""You are an AI designed to analyze a writer’s unique writing style. Please break down the writing style of the following text by its key characteristics. Focus on:

1.  **Tone and Voice**: (e.g., formal, casual, humorous, authoritative, personal, objective).
2.  **Sentence Structure**: (e.g., short and punchy, long and descriptive, varied, simple, complex).
3.  **Word Choice**: (e.g., simple, complex, jargon, slang, metaphorical).
4.  **Rhetorical Devices**: (e.g., questions, anecdotes, repetition, humor, direct address to the reader).
5.  **Formatting**: (e.g., use of bold, italics, lists, short paragraphs).

Provide a concise, bulleted summary of this style profile.

**Writing Sample:**
---
{text}
---
"""

        response = openai.ChatCompletion.create(
            model="gpt-4.5-preview-2025-02-27",
            messages=[
                {"role": "system", "content": "You are a world-class writing style analyst."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2, # Low temperature for analytical tasks
            max_tokens=500
        )
        return response.choices[0].message['content'].strip()
    except Exception as e:
        print(f"Error during style analysis: {e}")
        return None

def load_and_analyze_style():
    """Loads the sample article and analyzes its style on startup."""
    global STYLE_PROFILE
    try:
        with open("style_sample/linkedin_posts.txt", "r", encoding="utf-8") as f:
            sample_text = f.read()
        
        if not sample_text.strip():
            print("Warning: The linkedin_posts.txt file is empty. Style analysis skipped.")
            STYLE_PROFILE = "No style profile generated. Sample file is empty."
            return

        print("Analyzing writing style from linkedin_posts.txt...")
        STYLE_PROFILE = analyze_writing_style(sample_text)
        if STYLE_PROFILE:
            print("Style analysis complete. Profile stored.")
            print("--- STYLE PROFILE ---")
            print(STYLE_PROFILE)
            print("---------------------")
        else:
            print("Failed to analyze writing style.")

    except FileNotFoundError:
        print("Error: `style_sample/linkedin_posts.txt` not found.")
        STYLE_PROFILE = "No style profile generated. Sample file not found."
    except Exception as e:
        print(f"An error occurred while loading the style file: {e}")
        STYLE_PROFILE = f"No style profile generated due to an error: {e}"

@app.route('/generate', methods=['POST'])
def generate_content():
    """Generates content on a topic using the stored style profile."""
    if not STYLE_PROFILE or "No style profile" in STYLE_PROFILE:
        return jsonify({"error": f"Style profile is not available. Reason: {STYLE_PROFILE}"}), 500

    data = request.get_json()
    topic = data.get('topic')

    if not topic:
        return jsonify({"error": "Topic is required."}), 400

    try:
        prompt = f"""You are an AI that perfectly replicates a specific author's writing style.

**Author's Style Profile:**
---
{STYLE_PROFILE}
---

Now, write a 300-500 word piece in this exact style on the following topic:

**Topic:** "{topic}"
"""

        response = openai.ChatCompletion.create(
            model="gpt-4.5-preview-2025-02-27",
            messages=[
                {"role": "system", "content": "You are a master of stylistic mimicry in writing."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7, # Higher temperature for creative tasks
            max_tokens=800
        )
        generated_text = response.choices[0].message['content'].strip()
        return jsonify({"generated_text": generated_text})

    except Exception as e:
        print(f"Error during content generation: {e}")
        return jsonify({"error": "Failed to generate content."}), 500

if __name__ == '__main__':
    # Load and analyze the style on application startup
    load_and_analyze_style()
    # Run the Flask app
    app.run(debug=True)
