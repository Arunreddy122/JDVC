"""
Wake Word Listener Module for JDVC
"""
from voice.speech_to_text import listen_and_recognize
from utils.logger import logger

def wait_for_wake_word(wake_words: list = ["jdvc", "jd vc", "j d v c", "hey jdvc", "jdbc", "assistant", "hello"]) -> bool:
    """
    Continuously listens in the background until the wake word is detected.
    """
    logger.info("Listening for wake word (e.g., 'JDVC')...")
    
    while True:
        text = listen_and_recognize(timeout=5, phrase_time_limit=3, print_status=False)
        
        if text:
            for word in wake_words:
                if word in text:
                    logger.info("--- Wake word detected! ---")
                    return True
