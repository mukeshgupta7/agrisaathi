from __future__ import annotations

import os
from typing import Dict, Optional

import requests


class WeatherAPI:
    def __init__(self) -> None:
        self.api_key = os.getenv("OPENWEATHER_API_KEY", "")

    def fetch_forecast_from_query(self, query: str) -> Optional[Dict]:
        # Extremely simple location extraction: try last word if looks like a place
        location = query.strip().split()[-1]
        if not self.api_key:
            return None

        try:
            url = (
                "https://api.openweathermap.org/data/2.5/weather?q="
                f"{location}&appid={self.api_key}&units=metric"
            )
            res = requests.get(url, timeout=10)
            if res.status_code != 200:
                return None
            data = res.json()
            return {
                "location": data.get("name"),
                "temp_c": data.get("main", {}).get("temp"),
                "humidity": data.get("main", {}).get("humidity"),
                "condition": data.get("weather", [{}])[0].get("description"),
            }
        except Exception:
            return None


def get_weather_forecast(location: str) -> str:
    """
    Convenience wrapper expected by agents. Returns a short human-readable
    weather summary. Falls back to an offline message when API is not configured.
    """
    api = WeatherAPI()
    data = api.fetch_forecast_from_query(location)
    if not data:
        return f"Offline forecast for {location}: data not available."
    loc = data.get("location") or location
    cond = data.get("condition") or ""
    temp = data.get("temp_c")
    hum = data.get("humidity")
    temp_str = f"{temp}°C" if temp is not None else "N/A"
    hum_str = f"{hum}%" if hum is not None else "N/A"
    return f"{loc}: {cond}, Temp: {temp_str}, Humidity: {hum_str}"

