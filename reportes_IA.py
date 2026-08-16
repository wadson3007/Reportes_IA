from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

respuesta = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="¿Cuáles son los 3 indicadores más importantes para analizar el rendimiento de una acción en bolsa?"
)

print(respuesta.text)