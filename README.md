
# Weather App (Python + API)

## Overview
A simple CLI that fetches current weather for any city using the OpenWeatherMap API.

## Features
- Real-time weather via REST API
- Shows temperature, humidity, wind speed, and condition
- Handles common errors (invalid city, network issues)

## Tech Stack
- Python 3.x
- `requests` library

## Setup
1. Get a free API key from OpenWeatherMap.
2. Open `weather_app.py` and replace `YOUR_API_KEY_HERE` with your key.

## Install Dependencies
```bash
pip install -r requirements.txt
```

## Run
```bash
python weather_app.py
```

## Example
```
Enter city name (or 'exit' to quit): Chennai

Weather in Chennai:
🌡 Temperature: 31.7°C
💧 Humidity: 62%
💨 Wind Speed: 4.2 m/s
☁ Condition: Clear Sky
```

## Notes
- New API keys may take ~10–15 minutes to activate.
- If you see an error, the app prints the API's error message to help debug.
