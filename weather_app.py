import requests

API_KEY = "your_api_key_here"  # Replace with your OpenWeatherMap API key
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        main = data["main"]
        weather = data["weather"][0]

        print(f"\nWeather in {city}:")
        print(f"🌡 Temperature: {main['temp']}°C")
        print(f"💧 Humidity: {main['humidity']}%")
        print(f"☁ Condition: {weather['description'].title()}")
    else:
        print("❌ City not found or API error!")

def main():
    while True:
        city = input("Enter city name (or 'exit' to quit): ")
        if city.lower() == "exit":
            break
        get_weather(city)

if __name__ == "__main__":
    main()
