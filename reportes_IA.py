from google import genai
from dotenv import load_dotenv
import os
from faker import Faker
import random
import pandas as pd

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

df = pd.DataFrame(registros)
df["Total_venta"] = df["cantidad"] * df["precio_unitario"]

facturacion =df.groupby("plato_aleatorio")["Total_venta"].sum().sort_values(ascending=False)
venta_diaria = df.groupby("fecha_venta")["Total_venta"].mean()
mas_ingresos = df.groupby("fecha_venta")["Total_venta"].sum().sort_values(ascending=False).head(5)


load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

prompt = f"Eres un analista de negocios experto. Analiza los siguientes datos de ventas y genera un informe detallado (con maximo 300 palabras) con los siguientes puntos: 1. Resumen de ventas totales. 2. Plato más vendido. 3. Plato menos vendido. 4. Recomendaciones para mejorar las ventas. datos: Facturacion : {facturacion.to_string()} Ventas diarias : {venta_diaria.to_string()} Ventas con mas ingresos: {mas_ingresos.to_string()}"

respuesta = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=prompt
)

print(respuesta.text)