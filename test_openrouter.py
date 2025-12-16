from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# Create the client for OpenRouter
client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# Call the free  model
response = client.chat.completions.create(
    model="amazon/nova-2-lite-v1:free",
    messages=[
        {"role": "user", "content": "Tell me about Sachin Tendulkar"}
    ]
)
#print(response)
print(response.choices[0].message.content)
