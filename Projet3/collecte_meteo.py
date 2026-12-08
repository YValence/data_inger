import os
import requests
from dotenv import load_dotenv
import psycopg2
from datetime import datetime 


load_dotenv()

api_key = os.getenv("OPENWEATHER_API_KEY")
if api_key :
    print("API key loaded successfully.")
else:
    print("API key not found. Please check your .env file.")

params = {
    "q": "Paris",
    "appid": api_key,
    "units": "metric",
    "lang": "fr"
}


request = requests.get("https://api.openweathermap.org/data/2.5/weather", params=params)
if request.status_code == 200:
    data = request.json()
    ville = data["name"]
    temperature = data["main"]["temp"]
    humidité = data["main"]["humidity"]
    description = data["weather"][0]["description"]
    print(f"à {ville}, il fait {temperature}°C, humidité à {humidité}%, ciel: {description}.")

connexion = psycopg2.connect(
    host="localhost",
    port=5432,
    dbname=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD"),
)
print("Connecté à la base !")

curseur = connexion.cursor()
curseur.execute(
    "INSERT INTO meteo (ville, temperature, humidite, description, date_mesure) VALUES (%s, %s, %s, %s, %s)",
    (ville, temperature, humidité, description, datetime.now())
)
connexion.commit()
curseur.close()

connexion.close()
