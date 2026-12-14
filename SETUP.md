# JDVC Environment Setup & Installation Guide

This guide will walk you through setting up the environment and installing all required dependencies to run the JDVC AI Voice Assistant on Windows.

## Prerequisites
- **Python 3.8+**: Ensure you have a recent version of Python installed. You can download it from [python.org](https://www.python.org/).
- **Git**: (Optional but recommended) To version control your code.

## Step 1: Create a Virtual Environment
It is highly recommended to use a virtual environment to keep your project dependencies isolated.

1. Open your terminal (PowerShell or Command Prompt).
2. Navigate to your project folder:
   ```bash
   cd e:\JDVC
   ```
3. Create a virtual environment named `venv`:
   ```bash
   python -m venv venv
   ```
4. Activate the virtual environment:
   - On Windows:
     ```bash
     .\venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

## Step 2: Install Dependencies
Once your virtual environment is activated, you can install all required packages using the `requirements.txt` file.

1. Run the following command:
   ```bash
   pip install -r requirements.txt
   ```

### Notes on Dependencies:
- **SpeechRecognition**: Used for converting spoken audio into text.
- **pyttsx3**: Used for text-to-speech (TTS) capabilities offline.
- **PyAudio**: Required by SpeechRecognition to access the microphone. *(Note: If you face issues installing PyAudio on Windows, you may need to install the Microsoft Visual C++ Build Tools or use a pre-compiled wheel file).*
- **pywhatkit**: Used for automating tasks like sending WhatsApp messages or playing YouTube videos.
- **openai**: For connecting to OpenAI's language models (LLMs) to give the assistant its core intelligence.
- **streamlit**: Used for creating a beautiful and fast web-based user interface.
- **PyAutoGUI**: Used for automating mouse and keyboard actions on your system.
- **sqlite3**: This is included in Python's Standard Library, so it does not need to be installed via `pip`.

## Step 3: API Keys & Secrets Configuration
For modules like `google-generativeai` (Gemini) to work and give JDVC real intelligence, you need to set up API keys. To allow JDVC to send emails autonomously, you need SMTP credentials.

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey) and create a free Gemini API key.
2. (Optional) Generate an "App Password" for your Gmail account if you want JDVC to send emails on your behalf.
3. Create a file named `.env` in the root of the project (`e:\JDVC\.env`).
4. Add your secrets to the file like this:
   ```env
   GEMINI_API_KEY="your_actual_api_key_here"
   SMTP_EMAIL="your_email@gmail.com"
   SMTP_PASSWORD="your_gmail_app_password"
   ```

You are now fully set up and ready to run JDVC as an autonomous agent!
