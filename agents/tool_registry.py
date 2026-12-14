"""
Tool Registry for JDVC Orchestrator
Exports a list of available Python functions that Gemini can call automatically.
"""
from automation import commands
from automation import advanced_tools

def get_current_time() -> str:
    """Returns the current local time."""
    return commands.get_current_time()

def get_current_date() -> str:
    """Returns the current local date."""
    return commands.get_current_date()

def open_website(url: str) -> str:
    """Opens a website in the default browser. Provide the full URL (e.g. 'github.com')."""
    import webbrowser
    if not url.startswith("http"):
        url = "https://" + url
    webbrowser.open(url)
    return f"Opened website: {url}"

def search_google(query: str) -> str:
    """Searches Google for the specified query string. Use this to find information on the web."""
    return commands.search_google(query)

def play_youtube_video(video_name: str) -> str:
    """Searches and plays a video on YouTube based on the video name."""
    return commands.play_youtube(video_name)

def extract_text_from_pdf(file_path: str) -> str:
    """Reads a PDF file from the local disk and returns its text content. Use this to summarize or extract information from local PDFs."""
    return advanced_tools.read_pdf(file_path)

def send_email_to_user(email_address: str, subject: str, message_body: str) -> str:
    """Sends an email to the specified email address with the given subject and body."""
    return advanced_tools.send_email(email_address, subject, message_body)

def control_system_volume(action: str) -> str:
    """Controls the system volume. Provide 'up', 'down', or 'mute' as the action."""
    return commands.control_volume(action)

def type_text_on_keyboard(text: str) -> str:
    """Types the specified text automatically using the keyboard. Useful for dictation."""
    return commands.type_text(text)

def open_local_application(app_name: str) -> str:
    """Opens a local system application (like Notepad, Calculator, etc.) by its name."""
    return commands.open_application(app_name)

def take_computer_screenshot() -> str:
    """Takes a screenshot of the computer screen and saves it to the local folder."""
    return commands.take_screenshot()

def check_weather(city: str) -> str:
    """Checks the current real-time weather for the specified city name."""
    return commands.get_weather(city)

def delete_local_file(filename: str) -> str:
    """Deletes a file from the project root directory. Use this to delete screenshots or other generated files."""
    return commands.delete_file(filename)

def analyze_screen_with_vision(query: str) -> str:
    """Takes a screenshot of the computer screen and uses an AI Vision model to answer the query about what is on the screen."""
    return advanced_tools.analyze_screen(query)

def analyze_webcam_with_vision(query: str) -> str:
    """Takes a photo using the computer's webcam and uses an AI Vision model to answer the query about what it sees."""
    return advanced_tools.analyze_webcam(query)

def read_and_summarize_website(url: str) -> str:
    """Downloads the HTML from a website, extracts the text, and returns it. Use this to read articles or find information on specific pages."""
    return advanced_tools.summarize_website(url)

def get_computer_hardware_diagnostics() -> str:
    """Checks the real-time system diagnostics including CPU usage, RAM usage, and Battery life."""
    return advanced_tools.get_system_diagnostics()

# The master list of tools provided to the Gemini Agent Model
AVAILABLE_TOOLS = [
    get_current_time,
    get_current_date,
    open_website,
    search_google,
    play_youtube_video,
    extract_text_from_pdf,
    send_email_to_user,
    control_system_volume,
    type_text_on_keyboard,
    open_local_application,
    take_computer_screenshot,
    check_weather,
    delete_local_file,
    analyze_screen_with_vision,
    analyze_webcam_with_vision,
    read_and_summarize_website,
    get_computer_hardware_diagnostics
]
