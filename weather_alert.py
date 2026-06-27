import requests

def get_weather_data(city_name):
    """
    Fetches weather data from Open-Meteo API for a given city without needing an API key.
    """
    if not city_name:
        return {"error": "City name is missing."}
        
    try:
        # Step 1: Geocode the city name to get latitude and longitude using Open-Meteo Geocoding API
        geocode_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_params = {
            "name": city_name,
            "count": 1,
            "language": "en",
            "format": "json"
        }
        geo_response = requests.get(geocode_url, params=geo_params)
        geo_data = geo_response.json()
        
        if "results" not in geo_data or len(geo_data["results"]) == 0:
            return {"error": f"Could not find coordinates for city: {city_name}"}
            
        lat = geo_data["results"][0]["latitude"]
        lon = geo_data["results"][0]["longitude"]
        
        # Step 2: Fetch weather using the coordinates
        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_params = {
            "latitude": lat,
            "longitude": lon,
            "current_weather": True,
            "hourly": "relative_humidity_2m"
        }
        
        weather_response = requests.get(weather_url, params=weather_params)
        weather_data = weather_response.json()
        
        if "current_weather" in weather_data:
            current = weather_data["current_weather"]
            
            # The Open-Meteo API doesn't return a simple text description natively in the free tier
            # We can map WMO Weather interpretation codes to text
            wmo_code = current.get("weathercode", 0)
            description = get_wmo_description(wmo_code)
            
            # For humidity, we'll take the current hour's humidity from the hourly forecast
            # as Open-Meteo doesn't put humidity in the `current_weather` block by default.
            humidity = weather_data.get("hourly", {}).get("relative_humidity_2m", [50])[0]
            
            weather_info = {
                "temperature": current["temperature"],
                "humidity": humidity,
                "description": description,
            }
            return weather_info
        else:
            return {"error": "Error fetching weather data."}
            
    except Exception as e:
        return {"error": str(e)}

def get_wmo_description(code):
    """Map WMO code to human readable text."""
    weather_codes = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Slight snow fall",
        73: "Moderate snow fall",
        75: "Heavy snow fall",
        80: "Slight rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        95: "Thunderstorm",
        96: "Thunderstorm with slight hail",
        99: "Thunderstorm with heavy hail"
    }
    return weather_codes.get(code, "Unknown condition")


def predict_disease_risk(weather_data):
    """
    Analyzes humidity and temperature to predict disease risk.
    """
    if "error" in weather_data:
        return {"risk_level": "Unknown", "message": "Could not analyze risk due to missing weather data."}
        
    humidity = weather_data.get("humidity", 0)
    temp = weather_data.get("temperature", 0)
    
    risk_message = ""
    risk_level = "Low"
    
    if humidity > 80 and temp > 20 and temp < 30:
        risk_level = "High"
        risk_message = "High humidity and warm temperatures detected. Risk of fungal diseases like Late Blight and Powdery Mildew is HIGH."
    elif humidity > 70:
        risk_level = "Medium"
        risk_message = "Moderate humidity. Keep an eye out for early signs of fungal infections."
    elif temp > 35:
        risk_level = "Medium"
        risk_message = "High temperatures detected. Ensure adequate watering to prevent heat stress and related vulnerabilities."
    else:
        risk_level = "Low"
        risk_message = "Current weather conditions are generally favorable. Continue standard care."
        
    return {
        "risk_level": risk_level,
        "message": risk_message
    }
