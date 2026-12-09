# Weather App with Live OpenWeather API

## Project Description
A Python command-line weather application that fetches live
weather information and a five-day forecast using the
OpenWeather API.

## Technologies Used
- Python
- Requests
- OpenWeather API
- JSON
- python-dotenv
- VS Code

## Features
- Search weather by city name
- Display temperature in Celsius
- Display humidity and weather description
- Display wind speed
- Show a five-day weather forecast
- Handle invalid cities and network errors
- Protect the API key using environment variables

## How to Run
1. Install the required libraries:
   python -m pip install requests python-dotenv

2. Create a .env file containing:
   OPENWEATHER_KEY=your_own_api_key

3. Run:
   python weather.py

4. Enter a city name to view weather information.

## Testing
Tested with Hyderabad, Mumbai, Delhi, London,
New York, and an invalid city name.

## API Key Security
The API key is stored in a local .env file.
The .gitignore file prevents Git from tracking .env.
The actual API key must never be uploaded to GitHub.

## API Source
https://openweathermap.org/