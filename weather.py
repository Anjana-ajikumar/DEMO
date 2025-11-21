#weather_forecast app with api(openweathermap) integration 
import requests

API_KEY = "19f7d4550dbff101c3d20578981437c9"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"   # use "imperial" for Fahrenheit
    }
    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        city_name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"]

        print(f"\n🌍 Weather in {city_name}, {country}:")
        print(f"🌡️ Temperature: {temp}°C")
        print(f"☁️ Condition: {weather.capitalize()}\n")
    else:
        print("❌ City not found. Please try again.")

def main():
    print("🌦️ Weather App 🌦️")

    while True:
        city = input("Enter city name (or 'exit' to quit): ")
        if city.lower() == "exit":
            print("Goodbye! 👋")
            break
        get_weather(city)

if __name__ == "__main__":
    main()