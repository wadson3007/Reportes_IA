# Reportes automatizados con IA

Este proyecto genera datos ficticios de un restaurante y con IA se genera un reporte que se manda automaticamente a un correo a elegir

## Tecnologías

- python 3.13
- faker
- google-genai
- pandas
- schedule
- smtplib
- os

## Cómo usarlo

1. Clona el repositorio
2. Crea el entorno virtual con "py -3.13 -m venv venv"
3. Activalo el entorno virtual con "venv/Scripts/Activate.ps1"
4. Instala las librerias con "pip install -r requirements.txt"
5. Crea tu API key en Google AI studio
6. Vincula tu API en un .env con GEMINI_API_KEY=tu_API_key
7. Crea tu contraseña para aplicaciones de Google
8. Vincula el correo remitente en el .env con EMAIL_SENDER=tu_correo@gmail.com
9. Pon tu contraseña de aplicaciones en el .env para que sea posible acceder y mandar los correos con EMAIL_PASSWORD=la_contraseña_de_aplicaciones

## Qué hace

Envia un reporte generado por IA de manera automatica a tu correo