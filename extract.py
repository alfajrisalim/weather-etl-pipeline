import requests


def extract_weather(latitude, longitude):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"
    
    response = requests.get(url)
    if response.status_code != 200:
        raise Exception(f"API Error({response.status_code})")
    data = response.json()

    weather = {
        "latitude" : data["latitude"],
        "longitude" : data["longitude"],
        "elevation" : data["elevation"],
        "temperature" : data["current"]["temperature_2m"],
        "time" : data["current"]["time"]
    }

    return weather