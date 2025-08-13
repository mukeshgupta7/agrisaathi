from datasets.weather_api import get_weather_forecast
from app import get_uploaded_data

class WeatherAgent:
    async def handle(self, intent, entities, location):
        loc = location or entities.get("location", "Barabanki")

        # 1. Check uploaded CSV
        df = get_uploaded_data("weather")
        if df is not None:
            if 'location' in df.columns:
                filtered = df[df['location'].astype(str).str.lower() == str(loc).lower()]
            else:
                filtered = df.iloc[0:0]
            if not filtered.empty:
                row = filtered.iloc[0]
                description = row.get('description') or row.get('condition') or ""
                # Handle multiple possible temp column names
                temp_value = row.get('temperature')
                if temp_value is None:
                    temp_value = row.get('temp_c')
                if temp_value is None:
                    temp_value = row.get('temp')
                humidity_value = row.get('humidity')
                temp_str = f"{temp_value}°C" if temp_value is not None else "N/A"
                hum_str = f"{humidity_value}%" if humidity_value is not None else "N/A"
                return {
                    "answer": f"(From CSV) {loc}: {description}, Temp: {temp_str}, Humidity: {hum_str}",
                    "explanation": "Using user-uploaded weather CSV.",
                    "sources": ["CSV upload"]
                }

        # 2. Fallback to API
        forecast = get_weather_forecast(loc)
        return {
            "answer": f"Weather for {loc}: {forecast}",
            "explanation": "Fetched from OpenWeatherMap API.",
            "sources": ["OpenWeatherMap API"]
        }
