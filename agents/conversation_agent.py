"""
Conversational AI Agent (Gemini)

This module handles open-ended conversations and general knowledge questions
using the Google Gemini API. It maintains a short-term memory of the current session.
"""

import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure the Gemini API
api_key = os.getenv("GEMINI_API_KEY")
chat_session = None

if api_key:
    genai.configure(api_key=api_key)
    # Using the flash model because it is incredibly fast, perfect for voice assistants
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    # Initialize a chat session to maintain conversation memory automatically.
    # We pre-load the history with a system prompt to enforce short, voice-friendly answers.
    chat_session = model.start_chat(history=[
        {"role": "user", "parts": ["You are JDVC, a helpful, intelligent, and concise AI voice assistant. Speak naturally. Keep answers very short (1-2 sentences) so they are easy to listen to. Do not use markdown like asterisks or hashtags."]},
        {"role": "model", "parts": ["Understood. I am JDVC. I will keep my responses concise and conversational."]}
    ])
else:
    print("\nWARNING: GEMINI_API_KEY not found in .env file. Conversational AI will be disabled.\n")

def ask_gemini(prompt: str) -> str:
    """
    Sends a prompt to Gemini and maintains conversation history.
    
    Args:
        prompt (str): The user's spoken command.
        
    Returns:
        str: The AI's conversational response.
    """
    if not chat_session:
        return "My AI brain is not connected. Please add your Gemini API key to the dot env file."
        
    try:
        print("Thinking...")
        response = chat_session.send_message(prompt)
        
        # Clean up the text for voice output (remove any residual markdown)
        spoken_text = response.text.replace("*", "").replace("#", "").strip()
        return spoken_text
        
    except Exception as e:
        print(f"Gemini API Error: {e}")
        return "I am having trouble connecting to my AI brain right now."
