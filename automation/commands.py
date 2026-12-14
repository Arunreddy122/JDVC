"""
System Automation and Commands Module

This module contains modular functions to execute specific system tasks.
"""
import os
import datetime
import pywhatkit
import webbrowser
import pyautogui
import time
from utils.logger import logger

def open_chrome() -> str:
    """Opens the default web browser."""
    logger.info("Executing: Open Chrome")
    try:
        webbrowser.open("https://www.google.com")
        return "I have opened Google Chrome."
    except Exception as e:
        logger.error(f"Failed to open Chrome: {e}")
        return "Error opening Chrome."

def open_vscode() -> str:
    """Opens Visual Studio Code."""
    logger.info("Executing: Open VS Code")
    try:
        os.system("code")
        return "Opening Visual Studio Code now."
    except Exception as e:
        logger.error(f"Failed to open VS Code: {e}")
        return "I encountered an error trying to open VS Code."

def get_current_time() -> str:
    """Returns the current time formatted nicely."""
    now = datetime.datetime.now().strftime("%I:%M %p")
    return f"The current time is {now}."

def get_current_date() -> str:
    """Returns the current date formatted nicely."""
    today = datetime.datetime.now().strftime("%B %d, %Y")
    return f"Today's date is {today}."

def search_google(query: str) -> str:
    """Searches Google for the specified query."""
    search_term = query.replace("search google for", "").replace("search google", "").replace("search", "").strip()
    if not search_term:
        search_term = "latest news" 
        
    logger.info(f"Executing: Search Google for '{search_term}'")
    try:
        pywhatkit.search(search_term)
        return f"Searching Google for {search_term}."
    except Exception as e:
        logger.error(f"Search Google failed: {e}")
        return "Error searching Google."

def play_youtube(query: str) -> str:
    """Plays a video on YouTube based on the query."""
    video_term = query.replace("play on youtube", "").replace("play", "").strip()
    if not video_term:
        return "What would you like me to play on YouTube?"
        
    logger.info(f"Executing: Play YouTube '{video_term}'")
    try:
        pywhatkit.playonyt(video_term)
        return f"Playing {video_term} on YouTube."
    except Exception as e:
        logger.error(f"Play YouTube failed: {e}")
        return "Error playing video."

def control_volume(action: str) -> str:
    """Controls the system volume. Action can be 'up', 'down', or 'mute'."""
    logger.info(f"Executing: Control Volume ({action})")
    try:
        if action == "up":
            pyautogui.press("volumeup", presses=5)
            return "Volume increased."
        elif action == "down":
            pyautogui.press("volumedown", presses=5)
            return "Volume decreased."
        elif action == "mute":
            pyautogui.press("volumemute")
            return "Volume muted."
        return "Invalid volume action."
    except Exception as e:
        logger.error(f"Volume control failed: {e}")
        return "Error controlling volume."

def type_text(text: str) -> str:
    """Types the specified text using the keyboard."""
    logger.info(f"Executing: Type Text")
    try:
        time.sleep(2)
        pyautogui.write(text, interval=0.05)
        return "Text typed successfully."
    except Exception as e:
        logger.error(f"Typing text failed: {e}")
        return "Error typing text."

def open_application(app_name: str) -> str:
    """Opens a system application by name using the Windows search."""
    logger.info(f"Executing: Open Application ({app_name})")
    try:
        pyautogui.press("win")
        time.sleep(0.5)
        pyautogui.write(app_name, interval=0.05)
        time.sleep(0.5)
        pyautogui.press("enter")
        return f"Opened application {app_name}."
    except Exception as e:
        logger.error(f"Open application failed: {e}")
        return "Error opening application."

def take_screenshot() -> str:
    """Takes a screenshot of the current screen and saves it."""
    logger.info("Executing: Take Screenshot")
    try:
        filename = f"screenshot_{int(time.time())}.png"
        filepath = os.path.join(os.path.dirname(os.path.dirname(__file__)), filename)
        pyautogui.screenshot(filepath)
        return f"Screenshot saved successfully as {filename}."
    except Exception as e:
        logger.error(f"Screenshot failed: {e}")
        return "Error taking screenshot."

def get_weather(city: str) -> str:
    """Fetches the current weather for a specified city."""
    logger.info(f"Executing: Get Weather for {city}")
    try:
        import urllib.request
        # wttr.in is a simple weather API. Format 3 returns a short string: "London: ⛅️ +11°C"
        url = f"https://wttr.in/{city.replace(' ', '+')}?format=3"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=5) as response:
            weather_data = response.read().decode('utf-8').strip()
            return f"The weather in {city} is: {weather_data}"
    except Exception as e:
        logger.error(f"Weather fetch failed: {e}")
        return f"Error getting weather for {city}."

def delete_file(filename: str) -> str:
    """Deletes a file from the project directory."""
    logger.info(f"Executing: Delete File ({filename})")
    try:
        filepath = os.path.join(os.path.dirname(os.path.dirname(__file__)), filename)
        if os.path.exists(filepath):
            os.remove(filepath)
            return f"Successfully deleted {filename}."
        else:
            return f"Error: File {filename} not found."
    except Exception as e:
        logger.error(f"Delete file failed: {e}")
        return f"Error deleting file {filename}: {e}"
