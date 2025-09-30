from openai import OpenAI
import os
from decouple import config

os.environ['OPENAI_API_KEY'] = config('OPENAI_API_KEY')
client = OpenAI()

audio_file = open("audio.mp3", "rb")
response = client.audio.transcriptions.create(
    model="whisper-1",
    file=audio_file,
)

print(response.text)