from openai import OpenAI
import os
from decouple import config

os.environ['OPENAI_API_KEY'] = config('OPENAI_API_KEY')
client = OpenAI()

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    stream=True,
    messages=[
        {"role": "user","content": "Me fale sobre o etios sedan 2016"},
             ],
)

for chunk in response:
    if chunk.choices[0].delta.content is not None:
        print(chunk.choices[0].delta.content, end="", flush=True)
