import requests
import sys
from datetime import datetime

# ── Configuration ──────────────────────────────────────────────────────────────
API_KEY = "bdf0a1bddad574a63f28caceea6e3c60"          # Replace with your key from openweathermap.org
BASE_URL = "https://api.openweathermap.org/data/2.5"
UNITS = "metric"                        # "metric" = Celsius | "imperial" = Fahrenheit


# ── Helpers ────────────────────────────────────────────────────────────────────

def get_weather_emoji(condition: str) -> str:
    """Return an emoji matching the weather condition."""
    condition = condition.lower()
    if "clear" in condition:
        return "☀️"
    elif "cloud" in condition:
        return "☁️"
    elif "rain" in condition or "drizzle" in condition:
        return "🌧️"
    elif "thunder" in condition or "storm" in condition:
        return "⛈️"
    elif "snow" in condition:
        return "❄️"
    elif "mist" in condition or "fog" in condition or "haze" in condition:
        return "🌫️"
    elif "wind" in condition:
        return "💨"
    else:
        return "🌡️"


def celsius_to_fahrenheit(c: float) -> float:
    return round(c * 9 / 5 + 32, 1)


def format_time(unix_timestamp: int, offset: int) -> str:
    """Convert Unix UTC timestamp to local time string using UTC offset."""
    local_time = datetime.utcfromtimestamp(unix_timestamp + offset)
    return local_time.strftime("%I:%M %p")


def unit_symbol() -> str:
    return "°C" if UNITS == "metric" else "°F"


# ── API Calls ──────────────────────────────────────────────────────────────────

def fetch_current_weather(city: str) -> dict:
    """Fetch current weather for a city."""
    url = f"{BASE_URL}/weather"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": UNITS,
    }
    response = requests.get(url, params=params, timeout=10)

    if response.status_code == 401:
        print("\n❌ Invalid API key. Get a free one at https://openweathermap.org/api")
        sys.exit(1)
    elif response.status_code == 404:
        print(f"\n❌ City '{city}' not found. Check spelling and try again.")
        sys.exit(1)
    elif response.status_code != 200:
        print(f"\n❌ API error {response.status_code}: {response.json().get('message', 'Unknown error')}")
        sys.exit(1)

    return response.json()


def fetch_forecast(city: str) -> dict:
    """Fetch 5-day / 3-hour forecast for a city."""
    url = f"{BASE_URL}/forecast"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": UNITS,
        "cnt": 40,           # 5 days × 8 readings per day
    }
    response = requests.get(url, params=params, timeout=10)

    if response.status_code != 200:
        return None          # Forecast is optional; don't crash

    return response.json()


# ── Display Functions ──────────────────────────────────────────────────────────

def display_current(data: dict):
    """Print formatted current weather."""
    city        = data["name"]
    country     = data["sys"]["country"]
    condition   = data["weather"][0]["description"].title()
    emoji       = get_weather_emoji(condition)
    temp        = data["main"]["temp"]
    feels_like  = data["main"]["feels_like"]
    humidity    = data["main"]["humidity"]
    wind_speed  = data["wind"]["speed"]
    wind_unit   = "m/s" if UNITS == "metric" else "mph"
    visibility  = data.get("visibility", 0) / 1000       # Convert m → km
    sunrise     = format_time(data["sys"]["sunrise"], data["timezone"])
    sunset      = format_time(data["sys"]["sunset"],  data["timezone"])
    sym         = unit_symbol()

    print("\n" + "─" * 45)
    print(f"  {emoji}  {city}, {country}")
    print("─" * 45)
    print(f"  Condition   : {condition}")
    print(f"  Temperature : {temp}{sym}  (feels like {feels_like}{sym})")
    print(f"  Humidity    : {humidity}%")
    print(f"  Wind        : {wind_speed} {wind_unit}")
    print(f"  Visibility  : {visibility:.1f} km")
    print(f"  Sunrise     : {sunrise}   Sunset: {sunset}")
    print("─" * 45)


def display_forecast(data: dict):
    """Print a simple daily forecast summary (one entry per day)."""
    if not data:
        return

    print("\n  📅  5-Day Forecast")
    print("─" * 45)

    seen_dates = set()
    count = 0

    for item in data["list"]:
        dt      = datetime.utcfromtimestamp(item["dt"])
        date    = dt.strftime("%A, %b %d")

        if date in seen_dates:
            continue
        seen_dates.add(date)
        count += 1

        temp        = item["main"]["temp"]
        condition   = item["weather"][0]["description"].title()
        emoji       = get_weather_emoji(condition)
        sym         = unit_symbol()

        print(f"  {emoji}  {date:<18}  {temp}{sym}   {condition}")

        if count >= 5:
            break

    print("─" * 45)


# ── Main ───────────────────────────────────────────────────────────────────────

def main():
    print("╔══════════════════════════════════════════╗")
    print("║        🌍  Python Weather App            ║")
    print("║     Powered by OpenWeatherMap API        ║")
    print("╚══════════════════════════════════════════╝")

    if API_KEY == "your_api_key_here":
        print("\n⚠️  API key not set!")
        print("   1. Go to https://openweathermap.org/api")
        print("   2. Sign up for a free account")
        print("   3. Copy your API key")
        print("   4. Replace 'your_api_key_here' in weather.py\n")
        sys.exit(1)

    while True:
        print("\nOptions: Enter a city name | 'q' to quit")
        city = input("Enter city: ").strip()

        if city.lower() in ("q", "quit", "exit"):
            print("\nGoodbye! 👋\n")
            break

        if not city:
            print("⚠️  Please enter a city name.")
            continue

        print(f"\nFetching weather for '{city}'...")

        current_data  = fetch_current_weather(city)
        forecast_data = fetch_forecast(city)

        display_current(current_data)
        display_forecast(forecast_data)


if __name__ == "__main__":
    main()
