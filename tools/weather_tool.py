import requests
import os
from dotenv import load_dotenv

load_dotenv()

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

def get_weather(city: str):
    if not WEATHER_API_KEY:
        raise ValueError("WEATHER_API_KEY is not set")

    response = requests.get(
        "https://api.openweathermap.org/data/2.5/weather",
        params={"q": city, "appid": WEATHER_API_KEY, "units": "metric"},
        timeout=10,
    )
    if not response.ok:
        # raise_for_status() would put the API key in the error message
        raise RuntimeError(f"Weather lookup failed ({response.status_code}) for {city}")

    data = response.json()

    return {
        "city": city,
        "temperature_celsius": data["main"]["temp"],
        "condition": data["weather"][0]["description"]
    }
