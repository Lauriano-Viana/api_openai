from openai import OpenAI
import os
from decouple import config

os.environ['OPENAI_API_KEY'] = config('OPENAI_API_KEY')
client = OpenAI()

response = client.audio.speech.create(
    model="tts-1",
    input="Vai dá tudo certo!!",
    voice="shimmer",
)

with open("audio.mp3", "wb") as f:
    f.write(response.content)