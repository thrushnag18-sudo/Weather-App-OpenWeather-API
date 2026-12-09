import os
import requests
from dotenv import load_dotenv
from datetime import datetime, timezone, timedelta

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")

WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


def get_api_data(url, city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 401:
            print("Invalid API key or key not activated yet.")
            return None

        if response.status_code == 404:
            print("City not found. Please check the city name.")
            return None

        if response.status_code == 429:
            print("Too many requests. Please try again later.")
            return None

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        print("Network or API error. Check your internet connection.")
        return None

    except ValueError:
        print("Unable to read weather data.")
        return None


def display_weather(data):
    city = data.get("name", "Unknown")

    main = data.get("main", {})
    temperature = main.get("temp")
    humidity = main.get("humidity")

    weather = data.get("weather", [])
    description = (
        weather[0].get("description", "Not available")
        if weather else "Not available"
    )

    wind = data.get("wind", {})
    wind_speed = wind.get("speed")

    print("\n========== CURRENT WEATHER ==========")
    print("City:", city)

    if temperature is not None:
        print(f"Temperature: {temperature} °C")
    else:
        print("Temperature: Not available")

    if humidity is not None:
        print(f"Humidity: {humidity}%")
    else:
        print("Humidity: Not available")

    print("Weather:", description.capitalize())

    if wind_speed is not None:
        print(f"Wind Speed: {wind_speed} m/s")
    else:
        print("Wind Speed: Not available")


def display_forecast(data):
    print("\n========== 5-DAY FORECAST ==========")
    print(f"{'Date':<14}{'Temp (°C)':<14}Description")
    print("-" * 48)

    timezone_offset = data.get("city", {}).get("timezone", 0)
    daily = {}

    for item in data.get("list", []):
        timestamp = item.get("dt")

        if timestamp is None:
            continue

        local_time = (
            datetime.fromtimestamp(timestamp, tz=timezone.utc)
            + timedelta(seconds=timezone_offset)
        )

        date = local_time.strftime("%Y-%m-%d")

        # Choose the forecast nearest to noon each day
        distance_from_noon = abs(
            local_time.hour * 60 + local_time.minute - 12 * 60
        )

        if date not in daily or distance_from_noon < daily[date][0]:
            daily[date] = (distance_from_noon, item)

    if not daily:
        print("Forecast data not available.")
        return

    for date in sorted(daily)[:5]:
        item = daily[date][1]

        temperature = item.get("main", {}).get("temp")
        weather = item.get("weather", [])

        description = (
            weather[0].get("description", "Not available")
            if weather else "Not available"
        )

        temp_text = (
            f"{temperature:.1f}"
            if isinstance(temperature, (int, float))
            else "N/A"
        )

        print(f"{date:<14}{temp_text:<14}{description.capitalize()}")


def main():
    print("====================================")
    print("       PYTHON WEATHER APP")
    print("====================================")

    if not API_KEY or API_KEY == "your_private_key_here":
        print("Please add your API key to the .env file.")
        return

    while True:
        city = input("\nEnter city name (blank to exit): ").strip()

        if city == "":
            print("Thank you for using the Weather App!")
            break

        weather_data = get_api_data(WEATHER_URL, city)

        if weather_data is None:
            continue

        display_weather(weather_data)

        forecast_data = get_api_data(FORECAST_URL, city)

        if forecast_data is not None:
            display_forecast(forecast_data)


if __name__ == "__main__":
    main()