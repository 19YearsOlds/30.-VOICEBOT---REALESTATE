import openai
import requests

openai.api_key = "sk-739811082yjbeqpgkcijdtm"

def download_audio(url):
    response = requests.get(url)
    with open("call.mp3", "wb") as f:
        f.write(response.content)
    return open("call.mp3", "rb")

def transcribe_audio(audio_url):
    file = download_audio(audio_url)
    transcript = openai.Audio.transcribe("whisper-1", file)
    return transcript["text"]