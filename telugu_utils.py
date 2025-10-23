# telugu_utils.py
from googletrans import Translator

translator = Translator()

def translate_to_telugu(text):
    try:
        result = translator.translate(text, src='en', dest='te')
        return result.text
    except Exception as e:
        print(f"Translation error: {e}")
        return text

def translate_to_english(text):
    try:
        result = translator.translate(text, src='te', dest='en')
        return result.text
    except Exception as e:
        print(f"Translation error: {e}")
        return text