"""
JDVC - Futuristic Streamlit Dashboard

This module provides a visual graphical interface for JDVC.
Run this using: streamlit run ui/dashboard.py
"""
import streamlit as st
import sys
import os

# Add the parent directory to sys.path so we can import our modules correctly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from voice.speech_to_text import listen_and_recognize
from voice.text_to_speech import speak
from agents.orchestrator_agent import parse_and_execute
from database import db_manager

# --- Page Configuration ---
st.set_page_config(page_title="JDVC Core", page_icon="🤖", layout="centered")

# --- Futuristic Custom CSS ---
def apply_custom_css():
    st.markdown("""
    <style>
    /* Main Background */
    .stApp {
        background-color: #05050A;
        color: #E0E0FF;
        font-family: 'Courier New', Courier, monospace;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Headers */
    h1, h2, h3 {
        color: #00F0FF !important;
        text-shadow: 0px 0px 15px rgba(0, 240, 255, 0.6);
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    /* Status Indicator */
    .status-container {
        border: 1px solid #00F0FF;
        background-color: rgba(0, 240, 255, 0.05);
        border-radius: 4px;
        padding: 12px;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0px 0px 20px rgba(0, 240, 255, 0.2);
        font-weight: bold;
        letter-spacing: 1px;
    }
    
    /* Chat Bubbles */
    .user-bubble {
        background-color: rgba(26, 26, 46, 0.8);
        border-left: 4px solid #00F0FF;
        padding: 15px;
        border-radius: 0px 10px 10px 0px;
        margin-bottom: 10px;
        box-shadow: 0px 4px 6px rgba(0,0,0,0.3);
    }
    .jdvc-bubble {
        background-color: rgba(16, 16, 26, 0.8);
        border-right: 4px solid #FF0055;
        padding: 15px;
        border-radius: 10px 0px 0px 10px;
        margin-bottom: 25px;
        text-align: right;
        box-shadow: 0px 4px 6px rgba(0,0,0,0.3);
    }
    
    /* Timestamp */
    .timestamp {
        font-size: 0.75em;
        color: #555577;
        margin-top: 5px;
    }
    
    /* Button Styling Override */
    div.stButton > button:first-child {
        background-color: transparent;
        color: #00F0FF;
        border: 2px solid #00F0FF;
        border-radius: 30px;
        padding: 15px;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    div.stButton > button:first-child:hover {
        background-color: #00F0FF;
        color: #05050A;
        box-shadow: 0px 0px 20px rgba(0, 240, 255, 0.6);
    }
    </style>
    """, unsafe_allow_html=True)

apply_custom_css()

# --- Main UI ---
st.title("JDVC // Core System")
st.markdown("---")

# Dynamic Status Element
status_text = st.empty()
status_text.markdown("<div class='status-container'>SYSTEM STATUS: <span style='color:#00FF00;'>ONLINE & AWAITING INPUT</span></div>", unsafe_allow_html=True)

# Mic Button
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("🎙️ INITIALIZE WAKE SEQUENCE", use_container_width=True):
        # Update UI to listening
        status_text.markdown("<div class='status-container' style='border-color:#FF0055; box-shadow: 0px 0px 20px rgba(255, 0, 85, 0.4);'>SYSTEM STATUS: <span style='color:#FF0055;'>LISTENING TO AUDIO FEED...</span></div>", unsafe_allow_html=True)
        
        # 1. Listen for command
        command = listen_and_recognize(timeout=5, phrase_time_limit=10, print_status=False)
        
        if command:
            # Update UI to processing
            status_text.markdown("<div class='status-container' style='border-color:#FFFF00;'>SYSTEM STATUS: <span style='color:#FFFF00;'>PROCESSING INTENT...</span></div>", unsafe_allow_html=True)
            
            # 2. Process command
            response = parse_and_execute(command)
            
            # 3. Log to database
            db_manager.log_conversation(command, response)
            
            # 4. Speak response
            status_text.markdown("<div class='status-container' style='border-color:#FF0055;'>SYSTEM STATUS: <span style='color:#FF0055;'>TRANSMITTING AUDIO...</span></div>", unsafe_allow_html=True)
            speak(response)
            
        else:
            st.warning("No speech signature detected. Aborting sequence.")
            
        # Force a rerun to update the chat history and reset status
        st.rerun()

st.markdown("<br><br>", unsafe_allow_html=True)
st.subheader("MEMORY DATABANKS")

# --- Display History from DB ---
history = db_manager.get_recent_conversations(limit=10)

if not history:
    st.info("Databanks empty. Initialize a conversation to begin logging.")
else:
    # History comes back sorted newest first, but for chat we want oldest first (top to bottom)
    # Wait, actually, newest at the top is fine for a dashboard log.
    for row in history:
        user_cmd = row[0]
        ai_resp = row[1]
        timestamp = row[2]
        
        st.markdown(f"""
        <div class="user-bubble">
            <div><b>USER:</b> {user_cmd}</div>
            <div class="timestamp">LOG: {timestamp}</div>
        </div>
        <div class="jdvc-bubble">
            <div><b>JDVC:</b> {ai_resp}</div>
        </div>
        """, unsafe_allow_html=True)
