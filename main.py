"""
JDVC - AI Voice Assistant
Main Orchestrator

This file serves as the ultimate entry point, connecting all JDVC modules.
"""

import sys
import os
import subprocess

from utils.logger import logger
from voice.wake_word import wait_for_wake_word
from voice.speech_to_text import listen_and_recognize
from voice.text_to_speech import speak
from agents.orchestrator_agent import parse_and_execute
from database import db_manager

def process_command(command: str) -> bool:
    """
    Processes the user's command after the wake word is activated.
    Returns True to continue the loop, False to shut down.
    """
    logger.info(f"Processing Command: '{command}'")
    
    # 1. Route the command through the orchestrator agent
    response = parse_and_execute(command)
    
    # 2. Log the interaction into the memory database
    db_manager.log_conversation(command, response)
    
    # 3. Handle shutdown intent
    if response == "exit_command":
        speak("Shutting down JDVC. Goodbye!")
        logger.info("System shutdown triggered by voice command.")
        return False
        
    # 4. Speak the final response
    speak(response)
    return True

def run_voice_mode():
    """Runs JDVC in headless mode continuously listening for the wake word."""
    logger.info("INITIALIZING VOICE MODE")
    speak("JDVC is online. Say JDVC to wake me up.")
    
    running = True
    while running:
        wait_for_wake_word()
        speak("Yes? I am listening.")
        command = listen_and_recognize(timeout=5, phrase_time_limit=10, print_status=True)
        
        if command:
            running = process_command(command)
        else:
            speak("I didn't catch that. Going back to sleep.")

def run_ui_mode():
    """Launches the Streamlit Dashboard UI."""
    logger.info("LAUNCHING STREAMLIT UI")
    ui_path = os.path.join(os.path.dirname(__file__), "ui", "dashboard.py")
    
    try:
        subprocess.run(["streamlit", "run", ui_path])
    except KeyboardInterrupt:
        logger.info("Closing dashboard.")
    except Exception as e:
        logger.error(f"Failed to launch UI: {e}")

def main():
    # Console prints are fine here since it's the interactive pre-startup menu
    print("===========================================")
    print("          JDVC AI Voice Assistant          ")
    print("===========================================")
    print("How would you like to start the system?")
    print("1. Background Voice Mode (Wake Word Active)")
    print("2. Dashboard UI Mode (Visual Interface)")
    print("3. Exit System")
    print("===========================================")
    
    try:
        choice = input("Enter your choice (1/2/3): ").strip()
        
        if choice == '1':
            run_voice_mode()
        elif choice == '2':
            run_ui_mode()
        elif choice == '3':
            print("Exiting...")
            sys.exit(0)
        else:
            print("Invalid choice. Exiting.")
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\nExiting JDVC. Goodbye!")
        sys.exit(0)

if __name__ == "__main__":
    main()
