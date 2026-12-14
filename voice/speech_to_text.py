"""
Speech to Text Module for JDVC

This module handles listening to the user's voice via the microphone
and converting that spoken audio into text strings. 
"""

import speech_recognition as sr
import os
import time
from dotenv import load_dotenv
from utils.logger import logger

load_dotenv()
LANGUAGE = os.getenv("JDVC_LANGUAGE", None)

def listen_and_recognize(timeout: int = 5, phrase_time_limit: int = 10, print_status: bool = True) -> str:
    """
    Listens to the microphone and converts spoken words into text.
    """
    recognizer = sr.Recognizer()
    # Speed optimization: Stop listening faster after user finishes speaking (0.5s instead of default 0.8s)
    recognizer.pause_threshold = 0.5 
    
    mic = sr.Microphone()
    source = None
    for attempt in range(3):
        try:
            source = mic.__enter__()
            if mic.stream is not None:
                break
        except Exception as e:
            if print_status:
                logger.warning(f"Microphone initialization attempt {attempt + 1} failed: {e}")
        time.sleep(0.5)
        
    if source is None or mic.stream is None:
        logger.error("Microphone stream is None. The microphone device could not be opened after retries. "
                     "It may be in use by another application or disconnected.")
        return ""
        
    try:
        if print_status:
            logger.info("Listening for a command...")
        
        # Accuracy optimization: longer ambient noise calibration
        recognizer.adjust_for_ambient_noise(source, duration=1.0)
        
        audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
        
        if print_status:
            logger.info("Processing audio...")
        
        # Accuracy optimization: lock to specific language if configured
        if LANGUAGE:
            text = recognizer.recognize_google(audio, language=LANGUAGE)
        else:
            text = recognizer.recognize_google(audio)
        
        if print_status:
            logger.info(f"Recognized: {text}")
        return text.lower()
        
    except sr.WaitTimeoutError:
        if print_status:
            logger.warning("Listening timed out. No speech was detected.")
        return ""
    except sr.UnknownValueError:
        if print_status:
            logger.warning("Could not understand the audio. Please speak more clearly.")
        return ""
    except sr.RequestError as e:
        if print_status:
            logger.error(f"Network issue or API error: {e}")
        return ""
    except Exception as e:
        if print_status:
            logger.error(f"Unexpected error during speech recognition: {e}")
        return ""
    finally:
        if mic.stream is not None:
            try:
                mic.__exit__(None, None, None)
            except Exception as e:
                logger.error(f"Error closing microphone: {e}")

