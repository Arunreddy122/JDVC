# JDVC — Autonomous AI Voice Assistant

**JDVC** is a modular, multimodal AI voice assistant built in Python. It combines hands-free wake-word speech recognition, an autonomous **Gemini 2.5 Flash** function-calling orchestrator, desktop/web automation, computer vision (screen & webcam analysis), SQLite conversation memory, and a custom **Streamlit** dashboard.

---

## Key Features

- **Autonomous Agent Orchestration (`gemini-2.5-flash`)**
  Uses Gemini function calling (`agents/orchestrator_agent.py`) in an agentic execution loop over a curated registry of 17 tools (`agents/tool_registry.py`).
- **Dual Interaction Modes (`main.py`)**
  - **Voice Mode:** Continuously listens for wake words (`"jdvc"`, `"hey jdvc"`, etc.) via `SpeechRecognition` and responds using offline TTS (`pyttsx3`).
  - **Dashboard UI Mode:** Cyberpunk-themed Streamlit web interface (`ui/dashboard.py`) with push-to-talk audio capture, live status indicators, and memory history.
- **Vision & Document Intelligence**
  - **Screen & Webcam Vision:** Captures screenshots (`PyAutoGUI`) or webcam frames (`OpenCV`) and analyzes them with Gemini Vision.
  - **PDF & Web Extraction:** Extracts text from local PDFs (`PyPDF2`) and scrapes/summarizes web pages (`BeautifulSoup4`, `requests`).
- **System, Web & Communication Automation**
  - Controls system volume, types dictated text, launches applications, checks real-time weather (`wttr.in`), searches Google / plays YouTube (`pywhatkit`), reads CPU/RAM/battery diagnostics (`psutil`), and sends emails via Gmail SMTP.
- **Persistent Memory & Logging**
  - Stores conversation history and user preferences in SQLite (`database/memory.db`, auto-initialized by `database/db_manager.py`).
  - Outputs structured logs to console and `logs/jdvc.log` (`utils/logger.py`).

---

## Project Structure

```text
JDVC/
├── main.py                        # Entry point (Voice Mode & Streamlit UI Mode)
├── agents/
│   ├── orchestrator_agent.py      # Gemini 2.5 Flash function-calling loop
│   ├── tool_registry.py           # 17 registered tools exposed to the agent
│   ├── conversation_agent.py      # Conversational LLM helper
│   └── basic_agent.py             # Baseline command handler
├── automation/
│   ├── commands.py                # OS, browser, media, volume, weather, screenshots
│   └── advanced_tools.py          # Vision (screen/webcam), PDF, web scraper, email, diagnostics
├── voice/
│   ├── wake_word.py               # Continuous wake-word listener
│   ├── speech_to_text.py          # Microphone capture & STT
│   └── text_to_speech.py          # Offline TTS output
├── ui/
│   └── dashboard.py               # Streamlit visual dashboard
├── database/
│   └── db_manager.py              # SQLite persistence for conversations & preferences
├── utils/
│   └── logger.py                  # Console + rotating file logger
├── .env.example                   # Environment variable template
├── requirements.txt               # Python dependencies
├── SETUP.md                       # Detailed Windows environment setup guide
└── MCA_Project_Documentation.md   # Full academic project documentation
```

---

## Tech Stack

- **AI & Vision:** Google Generative AI (`gemini-2.5-flash`), OpenAI SDK, Pillow, OpenCV
- **Voice Pipeline:** `SpeechRecognition`, `PyAudio`, `pyttsx3`
- **Automation & System:** `PyAutoGUI`, `pywhatkit`, `psutil`, `PyPDF2`, `BeautifulSoup4`, `requests`
- **UI & Storage:** `Streamlit`, `SQLite3`, `python-dotenv`

---

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/Arunreddy122/JDVC.git
cd JDVC
```

### 2. Create and activate a virtual environment
```powershell
python -m venv venv
.\venv\Scripts\activate
```

### 3. Install dependencies
```powershell
pip install -r requirements.txt
```
*(See [SETUP.md](SETUP.md) for Windows-specific `PyAudio` notes.)*

### 4. Configure environment variables
Copy `.env.example` to `.env` and fill in your credentials:
```env
GEMINI_API_KEY="your_gemini_api_key_here"
SMTP_EMAIL="your_email@gmail.com"
SMTP_PASSWORD="your_gmail_app_password"
```

### 5. Run JDVC
```powershell
python main.py
```
Choose **1** for hands-free Wake Word Voice Mode, or **2** to launch the Streamlit dashboard (you can also run `streamlit run ui/dashboard.py` directly).

---

## Documentation

- [SETUP.md](SETUP.md) — Step-by-step installation & API key configuration guide
- [MCA_Project_Documentation.md](MCA_Project_Documentation.md) — Complete project report and architectural overview
