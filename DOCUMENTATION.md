# PROJECT REPORT
**Project Title:** JDVC - Autonomous AI Voice Assistant
**Degree:** Master of Computer Applications (MCA) Final Year Project

---

## 1. Abstract
Traditional voice assistants often rely on rigid, rule-based intent parsing architectures that limit their ability to handle complex, multi-step user requests. This project introduces **JDVC**, a highly scalable, autonomous Artificial Intelligence Voice Assistant. Unlike conventional systems, JDVC utilizes Large Language Model (LLM) function-calling capabilities (powered by Google Gemini) to act as an intelligent orchestrator. It listens to user commands via a continuous background wake-word system, dynamically reasons through complex tasks, and executes Python-based system tools autonomously. JDVC integrates speech recognition, text-to-speech, local system automation, web interactions, and a persistent SQLite memory database, all accessible through both a headless CLI and a modern web dashboard.

---

## 2. Introduction
In the era of rapid artificial intelligence advancement, Human-Computer Interaction (HCI) is shifting toward natural language processing. The objective of JDVC is to bridge the gap between simple conversational chatbots and actual desktop automation. 

JDVC is designed to understand natural language, but more importantly, to *take action* on the host machine. By leveraging an "Agentic Loop" architecture, JDVC does not just answer questions; it can physically control the computer, read local files, send emails, and navigate the web on the user's behalf. This project serves as a proof-of-concept for the future of localized, highly capable desktop AI agents.

---

## 3. Objectives
The primary objectives of the JDVC project are to:
1. **Develop a hands-free interface**: Implement a highly accurate wake-word listener and speech-to-text pipeline.
2. **Implement Autonomous Reasoning**: Utilize LLM function-calling to break down complex tasks (e.g., "Read this PDF and email a summary") into sequential, executable steps.
3. **Build Scalable Automation Tools**: Create a registry of discrete automation functions (volume control, application launching, web searching) that the AI can call dynamically.
4. **Ensure Persistence**: Develop a long-term memory system using SQLite to log interactions and user preferences.
5. **Provide a Graphical Dashboard**: Offer a futuristic, responsive UI for monitoring the AI's internal state and command history.

---

## 4. Modules
JDVC is built on a clean, modular architecture, ensuring separation of concerns and high scalability:

* **Voice Module (`voice/`)**: 
  * *Speech-to-Text (STT)*: Captures microphone input and converts it to text using Google's Web Speech API. Features background noise calibration and dynamic pause thresholds.
  * *Text-to-Speech (TTS)*: Uses `pyttsx3` (SAPI5) to generate offline, natural-sounding voice responses.
  * *Wake Word Listener*: A background thread that continuously listens for variations of the keyword "JDVC" without consuming high system resources.
* **Agents Module (`agents/`)**: 
  * *Orchestrator Agent*: The core intelligence layer. It maintains a session with Gemini 1.5 Flash, passing the user's prompt and executing requested tools in a loop until a final answer is formulated.
  * *Tool Registry*: A central mapping of strictly typed Python functions exposed to the LLM.
* **Automation Module (`automation/`)**: Contains the concrete implementation of tools. Features PyAutoGUI for keyboard/mouse macros, Pywhatkit for web searches, PyPDF2 for file parsing, and smtplib for email dispatch.
* **Database Module (`database/`)**: Manages the SQLite connection (`memory.db`). Handles the logging of every conversation (User Command, AI Response, Timestamp) and persistent user preferences.
* **UI Module (`ui/`)**: A Streamlit-based graphical dashboard featuring custom CSS for a futuristic aesthetic, providing real-time status updates and historical chat logs.

---

## 5. System Architecture
JDVC follows an **Agentic (ReAct) Architecture**:

1. **Trigger**: The `wake_word.py` script detects "JDVC" and wakes the system.
2. **Input**: `speech_to_text.py` captures the full user command.
3. **Orchestration**: `orchestrator_agent.py` sends the text to the Gemini API along with the `AVAILABLE_TOOLS` schema.
4. **Tool Execution Loop**: 
   * If the LLM determines a tool is needed (e.g., `extract_text_from_pdf`), it returns a `function_call`.
   * The Orchestrator intercepts this, speaks its reasoning aloud (*"Executing step: extract text from pdf"*), and runs the local Python function.
   * The result is fed back to the LLM. This loop continues until the task is complete.
5. **Output**: The LLM generates a final natural language response.
6. **Logging & Feedback**: The response is saved to SQLite by `db_manager.py` and spoken aloud by `text_to_speech.py`.

---

## 6. Technologies Used
* **Programming Language**: Python 3.8+
* **Artificial Intelligence**: Google Gemini API (`google-generativeai`)
* **Voice Processing**: `SpeechRecognition` (Google Web Speech API), `pyttsx3`, `PyAudio`
* **System Automation**: `PyAutoGUI` (Keyboard/Mouse), `os`, `webbrowser`, `pywhatkit`
* **File & Network Handling**: `PyPDF2` (Document parsing), `smtplib` (SMTP Emailing)
* **Database**: `sqlite3` (Built-in standard library)
* **User Interface**: `streamlit` (Web framework)
* **Environment Management**: `python-dotenv`

---

## 7. Advantages
* **Extensibility**: Adding a new feature is as simple as writing a Python function and adding it to the `tool_registry`. The LLM automatically learns how to use it.
* **Autonomous Task Solving**: Capable of handling multi-step tasks without needing explicit hardcoded `if/else` logic for every possible user phrase.
* **Production-Ready Logging**: Features a centralized `utils/logger.py` that captures all system events, errors, and traces to a persistent `jdvc.log` file.
* **Robust Error Handling**: External API calls and macro executions are wrapped in strict exception blocks, preventing system crashes during runtime anomalies.

---

## 8. Future Scope
While JDVC is highly capable, future iterations could include:
* **Local LLM Integration**: Replacing the cloud-based Gemini API with a local model (e.g., Llama 3 via Ollama) to ensure 100% offline capability and absolute data privacy.
* **Computer Vision**: Integrating a webcam feed to allow the assistant to "see" and analyze the user's physical environment or screen contents.
* **IoT Smart Home Control**: Expanding the automation module to interface with local network APIs to control smart lights, thermostats, and appliances.

---

## 9. How to Run the Project (Step-by-Step Guide)

If you are running this project for the very first time on a new computer, follow these exact steps:

### Step 1: Install Python
1. Go to the official Python website: [python.org/downloads](https://www.python.org/downloads/)
2. Download the latest version of Python (3.8 or higher).
3. **CRITICAL**: When running the installer, make sure to check the box that says **"Add Python to PATH"** before clicking Install.

### Step 2: Download the Project
1. Copy the JDVC project folder to your computer (e.g., `C:\JDVC`).
2. Open your computer's terminal (Command Prompt or PowerShell).
3. Navigate to the project folder by typing:
   ```bash
   cd C:\JDVC
   ```

### Step 3: Install Dependencies
JDVC relies on several external libraries. To install them, run the following command in your terminal:
```bash
pip install -r requirements.txt
```
*(Note: If you are on Windows and encounter errors installing `PyAudio`, you may need to download the appropriate PyAudio `.whl` file online or install Visual Studio C++ Build Tools).*

### Step 4: Configure API Keys
1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey) and generate a free Gemini API Key.
2. Inside the JDVC project folder, create a new file named exactly `.env`.
3. Open the `.env` file in Notepad and add your key:
   ```env
   GEMINI_API_KEY="paste_your_key_here"
   ```
4. *(Optional)* If you want JDVC to send emails, add your Gmail and App Password:
   ```env
   SMTP_EMAIL="your_email@gmail.com"
   SMTP_PASSWORD="your_app_password"
   ```

### Step 5: Start the Assistant
1. In your terminal, ensure you are still in the JDVC folder and run:
   ```bash
   python main.py
   ```
2. A menu will appear asking how you want to start JDVC.
   - Type **`1`** and press Enter to start **Background Voice Mode**. JDVC will listen silently until you say "JDVC".
   - Type **`2`** and press Enter to start the **Visual Dashboard**. This will automatically open a beautiful, futuristic web interface in your browser.

---

## 10. Conclusion
The JDVC AI Voice Assistant successfully demonstrates the transition from traditional, rigid conversational bots to dynamic, autonomous agents. By integrating advanced Natural Language Processing with robust local system automation, JDVC provides a highly capable, hands-free desktop experience. The modular architecture ensures that the system is not only reliable and fast today but serves as a scalable foundation for future AI integrations.
