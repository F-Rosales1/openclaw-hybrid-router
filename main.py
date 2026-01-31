
import ollama
import google.generativeai as genai
import os
import argparse
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# --- Configuration ---
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found. Please check your .env file.")

genai.configure(api_key=GOOGLE_API_KEY)

# Local Ollama Configuration (RTX Node)
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "127.0.0.1")
OLLAMA_PORT = os.getenv("OLLAMA_PORT", "11434")

# --- Model Clients ---
print(f"Connecting to Local Ollama at {OLLAMA_HOST}:{OLLAMA_PORT}...")
ollama_client = ollama.Client(host=f"http://{OLLAMA_HOST}:{OLLAMA_PORT}")

# Using Gemini 2.5 Pro as the expert model
# Note: Ensure your API key has access to this model version.
gemini_pro_model = genai.GenerativeModel('gemini-2.5-pro')

def classify_prompt_with_local_llm(user_prompt: str) -> str:
    """
    Uses the local LLM (Ollama) to classify the user's intent.
    This acts as the 'Router' or 'Gatekeeper'.
    """
    print("--- Classifying with Local Node (llama3) ---")
    
    classification_prompt = f"""
    You are a classification routing agent. Your only job is to determine if a user's request is "simple_chat" or "complex_task".
    
    Definitions:
    - "simple_chat": Greetings, small talk, thank yous, simple factoid questions (e.g., "What is the capital of France?").
    - "complex_task": Coding requests, creative writing, deep reasoning, technical analysis, data processing, step-by-step instructions.

    User request: "{user_prompt}"

    Response (RETURN ONLY ONE WORD: "simple_chat" OR "complex_task"):
    """

    try:
        response = ollama_client.chat(
            model='llama3',
            messages=[{'role': 'user', 'content': classification_prompt}],
            options={'temperature': 0.0} # Deterministic output
        )
        classification = response['message']['content'].strip().lower()
        
        # Simple heuristic to catch the keyword even if the model chats a bit
        if "complex_task" in classification:
            print(">>> Decision: COMPLEX TASK -> Routing to Gemini 2.5 Pro")
            return "complex_task"
        else:
            print(">>> Decision: SIMPLE CHAT -> Handling with Local Llama3")
            return "simple_chat"
            
    except Exception as e:
        print(f"Error connecting to Local Ollama: {e}")
        print(">>> Fallback: Defaulting to COMPLEX TASK due to local error.")
        return "complex_task"

def handle_request(user_prompt: str):
    """The main router function."""
    intent = classify_prompt_with_local_llm(user_prompt)

    if intent == "simple_chat":
        try:
            response = ollama_client.chat(
                model='llama3',
                messages=[{'role': 'user', 'content': user_prompt}]
            )
            print(f"\n[Local Llama3]: {response['message']['content']}")
        except Exception as e:
            print(f"Local Error: {e}")

    elif intent == "complex_task":
        try:
            response = gemini_pro_model.generate_content(user_prompt)
            print(f"\n[Gemini 2.5 Pro]: {response.text}")
        except Exception as e:
            print(f"Cloud API Error: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Hybrid AI Router: Offloads simple tasks to local Ollama, routes complex tasks to Gemini Pro.")
    parser.add_argument("prompt", nargs='?', type=str, help="The prompt to send.")
    args = parser.parse_args()

    if args.prompt:
        handle_request(args.prompt)
    else:
        print("--- Hybrid Router Interactive Mode ---")
        print("Type 'exit' to quit.")
        while True:
            try:
                user_input = input("\nYou: ")
                if user_input.lower() in ['exit', 'quit']:
                    break
                handle_request(user_input)
            except KeyboardInterrupt:
                break
