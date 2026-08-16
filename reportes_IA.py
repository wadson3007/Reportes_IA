from google import genai
from dotenv import load_dotenv
import os
from faker import Faker
import random

fake = Faker("es_CO")  # Configuración de Faker para generar datos en español colombiano

PRODUCTOS = {"Lechona" : 15000, "Arepa" : 3000, "Empanada" : 800, "Tamales" : 10000, "Chorizo" : 12000, "Morcilla" : 10000, "Bandeja paisa" : 30000}

registros = []

for _ in range(50):

    eleccion_plato = random.choice(list(PRODUCTOS.keys()))

    registro = {

        "fecha_venta" : fake.date_between(start_date='-60d', end_date='today'),
        "plato_aleatorio": eleccion_plato,
        "cantidad" : random.randint(1, 10),
        "precio_unitario" : PRODUCTOS[eleccion_plato],

    }

    registros.append(registro)


load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

prompt = f"Eres un analista de negocios experto. Analiza los siguientes datos de ventas y genera un informe detallado con los siguientes puntos: 1. Resumen de ventas totales. 2. Plato más vendido. 3. Plato menos vendido. 4. Recomendaciones para mejorar las ventas. datos: {registros}"

respuesta = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=prompt
)

print(respuesta.text)