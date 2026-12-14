"""
Text to Speech Module for JDVC
"""
import os
import time
import tempfile
import wave
import pyaudio
import numpy as np
import pyttsx3
from utils.logger import logger

def speak(text: str):
    """Converts a string of text into spoken audio and plays it via PyAudio (resampled to 44100Hz)."""
    if not text:
        return
        
    logger.info(f"JDVC Speaking: {text}")
    
    temp_wav = None
    try:
        # Create a temporary file path in the system temp directory
        temp_dir = tempfile.gettempdir()
        temp_wav = os.path.join(temp_dir, f"jdvc_speech_{os.getpid()}_{int(time.time() * 1000)}.wav")
        
        # Initialize engine
        engine = pyttsx3.init('sapi5')
        
        # Select David/Male voice if available
        try:
            voices = engine.getProperty('voices')
            for voice in voices:
                if "male" in voice.name.lower() or "david" in voice.name.lower():
                    engine.setProperty('voice', voice.id)
                    break
            else:
                if len(voices) > 0:
                    engine.setProperty('voice', voices[0].id)
        except Exception as e:
            logger.error(f"Error configuring voices: {e}")
            
        engine.setProperty('rate', 175)
        
        # Synthesize speech to a WAV file
        engine.save_to_file(text, temp_wav)
        engine.runAndWait()
        engine.stop()
        del engine
        
        # Play the WAV file using PyAudio
        if os.path.exists(temp_wav):
            p = None
            try:
                # Open the wave file and extract parameters
                wf = wave.open(temp_wav, 'rb')
                nchannels = wf.getnchannels()
                sampwidth = wf.getsampwidth()
                framerate = wf.getframerate()
                nframes = wf.getnframes()
                frames = wf.readframes(nframes)
                wf.close()
                
                # Resample 22050 Hz Mono to 44100 Hz Stereo (which is supported by all Windows output devices)
                if framerate == 22050 and sampwidth == 2 and nchannels == 1:
                    audio_data = np.frombuffer(frames, dtype=np.int16)
                    # Repeat each sample 4 times: 2x for rate (22050 -> 44100) and 2x for channels (Mono -> Stereo)
                    stereo_data = np.repeat(audio_data, 4)
                    play_data = stereo_data.tobytes()
                    play_rate = 44100
                    play_channels = 2
                else:
                    play_data = frames
                    play_rate = framerate
                    play_channels = nchannels
                
                # Initialize PyAudio and open playback stream
                p = pyaudio.PyAudio()
                stream = p.open(format=p.get_format_from_width(sampwidth),
                                channels=play_channels,
                                rate=play_rate,
                                output=True)
                
                # Play the audio data
                stream.write(play_data)
                
                # Close stream
                stream.stop_stream()
                stream.close()
                
            except Exception as play_err:
                logger.error(f"PyAudio playback failed: {play_err}")
            finally:
                if p is not None:
                    try:
                        p.terminate()
                    except Exception:
                        pass
            
            # Clean up the file
            try:
                os.remove(temp_wav)
            except Exception:
                pass
        else:
            logger.error("Speech WAV file was not generated.")
            
    except Exception as e:
        logger.error(f"Text-to-Speech Error: {e}")
        # Final cleanup attempt
        if temp_wav and os.path.exists(temp_wav):
            try:
                os.remove(temp_wav)
            except Exception:
                pass



