from config import API_KEY
from google import genai

client=genai.Client(api_key=API_KEY)

response=client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Hello  Gemini"
)

print(response.text)