import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# Works locally (.env) and on Streamlit Cloud (Secrets)
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY") or st.secrets["WEATHER_API_KEY"]


# ======================================================
# WEATHER AGENT
# ======================================================

def get_weather(city):
    """
    Fetch current weather information using OpenWeather API.
    """

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": WEATHER_API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params)

        if response.status_code != 200:
            return "Unable to fetch weather. Please check the city name."

        data = response.json()

        city_name = data["name"]
        country = data["sys"]["country"]

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]

        description = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]

        return (
            f"🌤 Weather Report\n\n"
            f"📍 City: {city_name}, {country}\n"
            f"🌡 Temperature: {temperature} °C\n"
            f"🤗 Feels Like: {feels_like} °C\n"
            f"💧 Humidity: {humidity}%\n"
            f"💨 Wind Speed: {wind_speed} m/s\n"
            f"☁ Condition: {description.title()}"
        )

    except Exception as e:
        return f"Weather Error: {e}"