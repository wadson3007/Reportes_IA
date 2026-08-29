import os
import random
import smtplib
import time
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

import pandas as pd
import schedule
from dotenv import load_dotenv
from faker import Faker
from google import genai

fake = Faker("es_CO")  # Configuración de Faker para generar datos en español colombiano

EMAIL_RECEIVER = input("Escriba el correo del destinatario: ")

PRODUCTOS = {
    "Lechona": 15000,
    "Arepa": 3000,
    "Empanada": 800,
    "Tamales": 10000,
    "Chorizo": 12000,
    "Morcilla": 10000,
    "Bandeja paisa": 30000,
}

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def tarea_diaria():

    registros = []

    for _ in range(50):
        eleccion_plato = random.choice(list(PRODUCTOS.keys()))

        registro = {
            "fecha_venta": fake.date_between(start_date="-60d", end_date="today"),
            "plato_aleatorio": eleccion_plato,
            "cantidad": random.randint(1, 10),
            "precio_unitario": PRODUCTOS[eleccion_plato],
        }

        registros.append(registro)

    df = pd.DataFrame(registros)
    df["Total_venta"] = df["cantidad"] * df["precio_unitario"]

    facturacion = (
        df.groupby("plato_aleatorio")["Total_venta"].sum().sort_values(ascending=False)
    )
    venta_diaria = df.groupby("fecha_venta")["Total_venta"].mean()
    mas_ingresos = (
        df.groupby("fecha_venta")["Total_venta"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    prompt = f"Eres un analista de negocios experto. Analiza los siguientes datos de ventas y genera un informe detallado (con maximo 300 palabras) con los siguientes puntos: 1. Resumen de ventas totales. 2. Plato más vendido. 3. Plato menos vendido. 4. Recomendaciones para mejorar las ventas. datos: Facturacion : {facturacion.to_string()} Ventas diarias : {venta_diaria.to_string()} Ventas con mas ingresos: {mas_ingresos.to_string()}. Ten en cuenta es aporte de cada plato ya que no se puede comparar la venta de un plato que cuesta 3000 con uno que cuesta 30000. Ademas, ten en cuenta que el informe debe ser claro y conciso, evitando tecnicismos innecesarios."

    respuesta = client.models.generate_content(
        model="gemini-3.6-flash", contents=prompt
    )

    def enviar_correo(asunto, cuerpo, remitente, destinatario, password):
        msg = MIMEMultipart()
        msg["From"] = remitente
        msg["To"] = destinatario
        msg["Subject"] = asunto

        msg.attach(MIMEText(cuerpo, "plain"))

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:
            servidor.login(remitente, password)
            servidor.sendmail(remitente, destinatario, msg.as_string())

        print("Correo enviado exitosamente.")

    enviar_correo(
        asunto="Informe de Ventas",
        cuerpo=respuesta.text,
        remitente=os.getenv("EMAIL_SENDER"),
        destinatario=EMAIL_RECEIVER,
        password=os.getenv("EMAIL_PASSWORD"),
    )


schedule.every().monday.at("18:00").do(tarea_diaria)

while True:
    schedule.run_pending()
    time.sleep(1)
