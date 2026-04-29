import os
import anthropic
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing

# Configure Anthropic API key
# Make sure to have ANTHROPIC_API_KEY in your .env file
try:
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not found in environment variables")
    client = anthropic.Anthropic(api_key=api_key)
except Exception as e:
    print(f"Failed to initialize Anthropic client: {e}")
    client = None


# Global variable to store the style profile
STYLE_PROFILE = None

def analyze_writing_style(text):
    """Analyzes the writing style of the given text using Claude."""
    if not client:
        error_msg = "Anthropic client not initialized."
        print(error_msg)
        return error_msg
        
    if not text or not text.strip():
        error_msg = "No text provided for style analysis."
        print(error_msg)
        return error_msg
        
    try:
        print("\n--- Starting style analysis ---")
        print(f"Analyzing text sample (first 200 chars): {text[:200]}...")
        
        prompt = f"""You are an AI designed to analyze a writer's unique writing style. Please break down the writing style of the following text by its key characteristics. Focus on:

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
        
        print("Sending style analysis request to Claude API...")
        
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            messages=[
                {"role": "user", "content": prompt}
            ],
            system="You are a world-class writing style analyst.",
            temperature=0.2, # Low temperature for analytical tasks
            max_tokens=500
        )
        
        if not message or not hasattr(message, 'content') or not message.content:
            error_msg = "Empty or invalid response from Claude API during style analysis"
            print(error_msg)
            return error_msg
            
        result = message.content[0].text.strip()
        print("Style analysis completed successfully.")
        print(f"Style profile length: {len(result)} characters")
        print(f"First 200 chars of style profile: {result[:200]}...")
        
        return result
        
    except Exception as e:
        error_msg = f"Error during style analysis: {str(e)}"
        print(error_msg)
        print(f"Error type: {type(e).__name__}")
        if hasattr(e, 'response') and hasattr(e.response, 'text'):
            print(f"API Response: {e.response.text}")
        import traceback
        traceback.print_exc()
        return error_msg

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

        print("Analyzing writing style from linkedin_posts.txt using Claude...")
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
    try:
        print("\n--- Received generate request ---")
        
        if not STYLE_PROFILE or "No style profile" in STYLE_PROFILE:
            error_msg = f"Style profile is not available. Reason: {STYLE_PROFILE}"
            print(f"Error: {error_msg}")
            return jsonify({"error": error_msg}), 500

        # --- Enhanced Request Logging ---
        print(f"Request Headers:\n{request.headers}")
        data = request.get_json(silent=True)  # Use silent=True to avoid exceptions
        
        if not data:
            print("Error: Failed to parse JSON or no JSON data received.")
            # Try to log the raw data if possible
            try:
                print(f"Raw request data: {request.get_data(as_text=True)}")
            except Exception as raw_data_error:
                print(f"Could not read raw request data: {raw_data_error}")
            return jsonify({"error": "Invalid or missing JSON data in request. Ensure Content-Type is 'application/json'."}), 400
            
        topic = data.get('topic')
        print(f"Topic received: {topic[:100]}..." if topic and len(topic) > 100 else f"Topic received: {topic}")

        if not topic:
            print("Error: Topic is required")
            return jsonify({"error": "Topic is required."}), 400

        if not client:
            print("Error: Anthropic client not initialized")
            return jsonify({"error": "Anthropic client not initialized."}), 500

        try:
            prompt = f"""You are an AI that perfectly replicates a specific author's writing style.

**Author's Style Profile:**
---
{STYLE_PROFILE}
---

Now, write a 300-500 word piece in this exact style on the following topic:

**Topic:** "{topic}"
"""
            print("Sending request to Claude API...")
            
            message = client.messages.create(
                model="claude-sonnet-4-20250514",
                messages=[
                    {"role": "user", "content": prompt}
                ],
                system="You are a master of stylistic mimicry in writing.",
                temperature=0.7,  # Higher temperature for creative tasks
                max_tokens=800
            )
            
            print("Received response from Claude API")
            
            if not message or not hasattr(message, 'content') or not message.content:
                print("Error: Empty or invalid response from Claude API")
                return jsonify({"error": "Empty or invalid response from Claude API"}), 500
                
            generated_text = message.content[0].text.strip()
            print(f"Generated text length: {len(generated_text)} characters")
            
            return jsonify({"generated_text": generated_text})

        except Exception as api_error:
            print(f"API Error: {str(api_error)}")
            print(f"Error type: {type(api_error).__name__}")
            if hasattr(api_error, 'response') and hasattr(api_error.response, 'text'):
                print(f"API Response: {api_error.response.text}")
            return jsonify({
                "error": "Failed to generate content.",
                "details": str(api_error),
                "type": type(api_error).__name__
            }), 500
            
    except Exception as e:
        print(f"Unexpected error in generate_content: {str(e)}")
        print(f"Error type: {type(e).__name__}")
        import traceback
        traceback.print_exc()
        return jsonify({
            "error": "An unexpected error occurred.",
            "details": str(e),
            "type": type(e).__name__
        }), 500

if __name__ == '__main__':
    if client:
        # Load and analyze the style on application startup
        load_and_analyze_style()
        # Run the Flask app
        app.run(debug=True, port=5001) # Running on a different port to avoid conflict
    else:
        print("Could not start the server because Anthropic client failed to initialize.")
        print("Please ensure your ANTHROPIC_API_KEY is set correctly in the .env file.")
