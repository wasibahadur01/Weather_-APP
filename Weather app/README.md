# 🌍 Python Weather App

A command-line weather app built with Python that fetches **live weather data** and a **5-day forecast** using the OpenWeatherMap API.

## Features

- ✅ Live current weather (temperature, humidity, wind, visibility)
- ✅ Sunrise and sunset times (converted to local timezone)
- ✅ 5-day daily forecast with condition emojis
- ✅ Air quality index + pollutant breakdown (PM2.5, PM10, O3, NO2, SO2, CO)
- ✅ Basic farming advisory (heat/frost/humidity/wind/rain risk tips)
- ✅ Data-source note explaining differences vs. other weather apps
- ✅ Supports any city worldwide
- ✅ Clean, readable terminal output
- ✅ Handles errors gracefully (invalid city, bad API key, network issues)

## Demo Output

```
╔══════════════════════════════════════════╗
║        🌍  Python Weather App            ║
║     Powered by OpenWeatherMap API        ║
╚══════════════════════════════════════════╝

Enter city: Islamabad

─────────────────────────────────────────────
  ☀️  Islamabad, PK
─────────────────────────────────────────────
  Condition   : Clear Sky
  Temperature : 34°C  (feels like 33°C)
  Humidity    : 28%
  Wind        : 3.5 m/s
  Visibility  : 10.0 km
  Sunrise     : 05:18 AM   Sunset: 07:42 PM
─────────────────────────────────────────────

  📅  5-Day Forecast
─────────────────────────────────────────────
  ☀️  Tuesday, Jun 17       35°C   Clear Sky
  🌧️  Wednesday, Jun 18     29°C   Light Rain
  ☁️  Thursday, Jun 19      31°C   Overcast Clouds
  ☀️  Friday, Jun 20        36°C   Clear Sky
  ☀️  Saturday, Jun 21      37°C   Clear Sky
─────────────────────────────────────────────

  🟠  Air Quality: Moderate (AQI 3/5)
─────────────────────────────────────────────
  PM2.5 : 35.2 µg/m³
  PM10  : 60.1 µg/m³
  O3    : 45.0 µg/m³
  NO2   : 12.3 µg/m³
  SO2   : 5.1 µg/m³
  CO    : 250.4 µg/m³
─────────────────────────────────────────────

  🌾  Farming Advisory (basic heuristic, not satellite data)
─────────────────────────────────────────────
  🏜️  Low humidity — soil may dry faster, consider extra watering.
─────────────────────────────────────────────

  ℹ️  Data note
─────────────────────────────────────────────
  Source      : OpenWeatherMap (nearest station/model)
  Coordinates : 33.6844, 73.0479
  Other apps (e.g. iOS Weather) use different providers
  and station locations — differences of a few degrees
  between apps are normal, not a bug.
─────────────────────────────────────────────
```

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| `requests` | HTTP calls to the API |
| OpenWeatherMap API | Live weather data |
| `datetime` | Timezone conversion |

## Setup & Run

**1. Clone the repo**
```bash
git clone https://github.com/YOUR_USERNAME/weather-app.git
cd weather-app
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Get a free API key**
- Sign up at [openweathermap.org](https://openweathermap.org/api)
- Copy your API key (free tier is enough)

**4. Add your API key**

Open `weather.py` and replace line 6:
```python
API_KEY = "your_api_key_here"   # ← paste your key here
```

**5. Run the app**
```bash
python weather.py
```

## What I Learned

- Making HTTP GET requests with the `requests` library
- Parsing JSON responses from a REST API
- Handling API errors (404 city not found, 401 invalid key, timeouts)
- Converting Unix timestamps to readable local time using UTC offsets
- Combining multiple API endpoints (weather, forecast, air pollution) in one app
- Writing simple rule-based logic to turn raw data into useful advice
- Structuring a Python project with functions and clean separation of concerns

## Notes on Data Accuracy

Weather numbers can differ by a few degrees between apps (e.g. vs. iOS Weather) because each provider uses different stations, models, and update frequencies. This is normal and not a bug — the app prints a short data-source note each run to make this clear.

The farming advisory is a simple rule-based heuristic built from temperature, humidity, wind, and rain probability — it is **not** satellite soil-moisture data. OpenWeather offers a dedicated paid agriculture API for that level of detail.

## Future Improvements

- [ ] Save favourite cities
- [ ] Add a GUI using `tkinter`
- [ ] Show hourly forecast as a chart using `matplotlib`
- [ ] Support searching by latitude/longitude

---

Built by [Wasi](https://github.com/YOUR_USERNAME) · Powered by [OpenWeatherMap](https://openweathermap.org)
