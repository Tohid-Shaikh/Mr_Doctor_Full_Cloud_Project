
import requests, uuid
from config import AZURE_TTS_KEY, AZURE_TTS_REGION

def speak(text):
    url = f"https://{AZURE_TTS_REGION}.tts.speech.microsoft.com/cognitiveservices/v1"
    headers = {
        "Ocp-Apim-Subscription-Key": AZURE_TTS_KEY,
        "Content-Type": "application/ssml+xml",
        "X-Microsoft-OutputFormat": "audio-16khz-32kbitrate-mono-mp3",
        "User-Agent": "MrDoctorApp"
    }
    ssml = f"""<speak version='1.0' xml:lang='en-US'>
    <voice xml:lang='en-US' name='en-US-GuyNeural'>{text}</voice></speak>"""
    response = requests.post(url, headers=headers, data=ssml.encode("utf-8"))
    return response.content
