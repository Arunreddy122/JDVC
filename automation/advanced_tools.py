"""
Advanced Tools Module for Autonomous Agents
Contains logic for reading PDFs and sending emails.
"""
import smtplib
from email.message import EmailMessage
import PyPDF2
import os
from dotenv import load_dotenv

load_dotenv()

def read_pdf(file_path: str) -> str:
    """Reads a PDF file and extracts its text."""
    # Resolve absolute path if necessary
    if not os.path.isabs(file_path):
        file_path = os.path.abspath(file_path)
        
    try:
        if not os.path.exists(file_path):
            return f"Error: File not found at {file_path}"
            
        text = ""
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        return text if text else "Error: Could not extract text from the PDF. It might be an image."
    except Exception as e:
        return f"Error reading PDF: {e}"

def send_email(to_email: str, subject: str, body: str) -> str:
    """Sends an email using SMTP configuration."""
    sender_email = os.getenv("SMTP_EMAIL")
    sender_password = os.getenv("SMTP_PASSWORD")
    
    if not sender_email or not sender_password:
        return "Error: SMTP_EMAIL or SMTP_PASSWORD not found in .env file. Could not send."
        
    try:
        msg = EmailMessage()
        msg.set_content(body)
        msg['Subject'] = subject
        msg['From'] = sender_email
        msg['To'] = to_email

        # Using Gmail SMTP by default, you can change this to outlook/yahoo if needed
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(sender_email, sender_password)
        server.send_message(msg)
        server.quit()
        return f"Successfully sent email to {to_email}"
    except Exception as e:
        return f"Error sending email: {e}"

def analyze_screen(query: str) -> str:
    """Takes a screenshot and uses Gemini Vision to answer a query about it."""
    try:
        import pyautogui
        import google.generativeai as genai
        import PIL.Image
        import time

        filename = f"vision_screenshot_{int(time.time())}.png"
        filepath = os.path.join(os.path.dirname(os.path.dirname(__file__)), filename)
        pyautogui.screenshot(filepath)

        img = PIL.Image.open(filepath)
        
        # We instantiate a new model instance here to avoid passing images through the main text loop
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content([f"Look at this screenshot of my computer. {query}", img])
        
        # Cleanup (Ignore Windows file lock errors)
        try:
            img.close()
            os.remove(filepath)
        except Exception:
            pass
            
        return response.text
    except Exception as e:
        return f"Error analyzing screen: {e}"

def analyze_webcam(query: str) -> str:
    """Takes a picture from the webcam and uses Gemini Vision to answer a query about it."""
    try:
        import cv2
        import google.generativeai as genai
        import PIL.Image
        import time

        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            return "Error: Could not open the webcam."
            
        ret, frame = cap.read()
        cap.release()
        
        if not ret:
            return "Error: Could not capture an image from the webcam."
            
        filename = f"vision_webcam_{int(time.time())}.png"
        filepath = os.path.join(os.path.dirname(os.path.dirname(__file__)), filename)
        cv2.imwrite(filepath, frame)

        img = PIL.Image.open(filepath)
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content([f"Look at this image from my webcam. {query}", img])
        
        # Cleanup (Ignore Windows file lock errors)
        try:
            img.close()
            os.remove(filepath)
        except Exception:
            pass
            
        return response.text
    except Exception as e:
        return f"Error analyzing webcam: {e}"

def summarize_website(url: str) -> str:
    """Downloads a website, extracts the text, and returns a summary."""
    try:
        import requests
        from bs4 import BeautifulSoup
        
        if not url.startswith("http"):
            url = "https://" + url
            
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.extract()
            
        text = soup.get_text()
        # Break into lines and remove leading and trailing space on each
        lines = (line.strip() for line in text.splitlines())
        # Break multi-headlines into a line each
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        # Drop blank lines
        text = '\n'.join(chunk for chunk in chunks if chunk)
        
        # Truncate text to avoid massive token usage (just first ~4000 characters for summary)
        truncated_text = text[:4000]
        return f"Here is the text extracted from {url}:\n\n{truncated_text}\n\nPlease summarize this text for the user."
    except Exception as e:
        return f"Error reading website: {e}"

def get_system_diagnostics() -> str:
    """Returns CPU, RAM, and Battery statistics."""
    try:
        import psutil
        
        cpu_percent = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory()
        ram_percent = ram.percent
        
        battery_str = "No battery detected (Desktop)"
        if hasattr(psutil, "sensors_battery"):
            battery = psutil.sensors_battery()
            if battery:
                battery_str = f"{battery.percent}% battery remaining, Plugged in: {battery.power_plugged}"
                
        return f"System Diagnostic: CPU Usage is {cpu_percent}%. RAM Usage is {ram_percent}%. {battery_str}."
    except Exception as e:
        return f"Error getting system diagnostics: {e}"
