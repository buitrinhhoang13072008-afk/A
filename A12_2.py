import json
import os
import urllib.parse
import urllib.request

API_KEY = os.getenv("OPENWEATHER_API_KEY", "YOUR_API_KEY_HERE")


def kelvin_to_celsius(kelvin: float) -> float:
    return kelvin - 273.15


def get_weather(municipality: str, api_key: str) -> tuple[str, float]:
    params = urllib.parse.urlencode({
        "q": municipality,
        "appid": api_key,
    })
    url = f"https://api.openweathermap.org/data/2.5/weather?{params}"

    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read().decode("utf-8"))

    description = data["weather"][0]["description"]
    temp_kelvin = data["main"]["temp"]
    temp_celsius = kelvin_to_celsius(temp_kelvin)
    return description, temp_celsius


def main() -> None:
    municipality = input("Enter municipality name: ").strip()
    if not municipality:
        print("Municipality name cannot be empty.")
        return

    if API_KEY == "YOUR_API_KEY_HERE" or not API_KEY:
        print("Please set your OpenWeather API key first.")
        return

    try:
        description, temp_celsius = get_weather(municipality, API_KEY)
        print(f"Weather: {description}")
        print(f"Temperature: {temp_celsius:.1f} °C")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"Municipality '{municipality}' not found.")
        elif e.code == 401:
            print("Invalid or inactive API key.")
        else:
            print(f"HTTP error occurred: {e.code}")
    except Exception as e:
        print(f"Failed to retrieve weather data: {e}")


if __name__ == "__main__":
    main()