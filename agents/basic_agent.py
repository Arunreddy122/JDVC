"""
Basic Intent Parser Agent

This module handles simple command routing using a clean if-else architecture.
It parses the text and calls the correct function from the automation module.
"""
from automation import commands
from agents import conversation_agent
from agents import automation_agent

def parse_and_execute(command: str) -> str:
    """
    Parses the voice command string and routes it to the correct automation function.
    If no local command matches, it falls back to the Gemini AI for a conversational response.
    """
    if not command:
        return "I didn't catch that."

    # Intent routing using clean if-else blocks (Rule-based Agent)
    # We use strict keyword matching here so we don't accidentally hijack conversational queries
    
    if "what time is it" in command or "current time" in command or command == "time":
        return commands.get_current_time()
        
    elif "what is the date" in command or "current date" in command or command == "date":
        return commands.get_current_date()
        
    elif "open chrome" in command or "open browser" in command:
        return commands.open_chrome()
        
    elif "open code" in command or "open visual studio" in command or "open vs code" in command:
        return commands.open_vscode()
        
    elif "play" in command and "youtube" in command:
        return commands.play_youtube(command)
        
    elif "search google for" in command:
        return commands.search_google(command)
        
    elif "exit" in command or "stop" in command or "quit" in command or "shut down" in command:
        return "exit_command"
        
    else:
        # Check advanced automation commands (PyAutoGUI)
        automation_response = automation_agent.handle_automation(command)
        if automation_response:
            return automation_response
            
        # FALLBACK: If no explicit local command was detected, send the prompt to Gemini
        return conversation_agent.ask_gemini(command)
