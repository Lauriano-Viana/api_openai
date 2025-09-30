from openai import OpenAI
import os
from decouple import config

os.environ['OPENAI_API_KEY'] = config('OPENAI_API_KEY')
client = OpenAI()

response = client.images.generate(
    model="dall-e-3",
    prompt="Carro de luxo com design moderno e tecnologia avançada",
    n=1,
    size="1024x1024",
    quality="standard",
    #response_format="url",
    )

print(response.data[0].url)
