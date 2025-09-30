from openai import OpenAI
import os
from decouple import config

os.environ['OPENAI_API_KEY'] = config('OPENAI_API_KEY')
client = OpenAI()

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    stream=True,
    messages=[
        {"role": "system","content": "Você é um assistente de vendas de carros"},
        {"role": "user","content": "Me fale sobre o etios sedan 2016"},
             ],
    temperature=0.2,
    max_tokens=150,
)

for chunk in response:
    if chunk.choices[0].delta.content is not None:
        print(chunk.choices[0].delta.content, end="", flush=True)
