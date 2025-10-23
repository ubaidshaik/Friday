# voice_output.py — Clear Telugu TTS + English Fallback
from gtts import gTTS
import os

def text_to_speech_wav(text, filename="output.wav", lang='en'):
    """Convert text to speech and save as WAV file"""
    try:
        if lang == 'te':  # Telugu
            tts = gTTS(text=text, lang='te', slow=False, tld='co.in')  # Use Indian server for better accent
            tts.save(filename)
            return os.path.abspath(filename)
        else:  # English
            from pyttsx3 import init
            engine = init()
            engine.setProperty('rate', 160)  # Slower for clarity
            engine.setProperty('volume', 0.9)
            engine.save_to_file(text, filename)
            engine.runAndWait()
            return os.path.abspath(filename)
    except Exception as e:
        print(f"Error generating audio: {e}")
        return None