"""
Provides functions to query the OpenWeather API and format the returned data.
"""

import requests
import os

def get_weather_by_city(city: str):
    api_key = os.getenv('OPENWEATHER_API_KEY')
    base_url = 'https://api.openweathermap.org/data/2.5/weather'

    params = {
        'q': city,  
        'appid': api_key,
        'units': 'metric'
    }

    response = requests.get(base_url, params=params)
    response.raise_for_status()
    return response.json()


def format_weather_data(weather_json):
    main = weather_json.get('main', {})
    weather = weather_json.get('weather', [{}])[0]
    wind = weather_json.get('wind', {})
    city = weather_json.get('name', '')

    temp_c = main.get('temp')
    humidity = main.get('humidity')
    wind_speed = wind.get('speed')
    condition = weather.get('description')

    return (
        f"City: {city}\n"
        f"Temperature: {temp_c}°C\n"
        f"Humidity: {humidity}%\n"
        f"Wind Speed: {wind_speed} m/s\n"
        f"Condition: {condition}"
    )