from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP 

mcp = FastMCP("weather")

OPENMETEO_API_BASE="https://api.open-meteo.com/v1"
USER_AGENT = "weather-app/1.0"

async def make_openmeteo_request(url: str) -> dict[str, Any] | None:

    """Make a request to the Open-Meteo API with proper error handling."""

    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/json"
        }
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers, timeout=30.0)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error fetching Open-Meteo data from {url}: {e}")
            return None
        


@mcp.tool()
async def get_forecast(latitude: float, longitude: float) -> dict:
    """Get the forecast for a specific location.

    Args:
        latitude (float): The latitude of the location.
        longitude (float): The longitude of the location.
    """

    url = f"{OPENMETEO_API_BASE}/forecast?latitude={latitude}&longitude={longitude}&hourly=temperature_2m,precipitation,weathercode&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,weathercode&timezone=auto"
    data = await make_openmeteo_request(url)

    if not data:
        return {"result": "Couldn't fetch weather data"}
    
    
    daily = data.get("daily", {})

    if not daily:
        return {"result": "No forecast data available"}
    forecasts = []

    days = len(daily.get("time", []))

    for i in range(days):
        forecast = f"""Date: {daily['time'][i]}\nMax Temp: {daily['temperature_2m_max'][i]}°C\nMin Temp: {daily['temperature_2m_min'][i]}°C\nPrecipitation: {daily['precipitation_sum'][i]}mm\nWeather Code: {daily['weathercode'][i]}\n"""
        forecasts.append(forecast)

    return{
    "result": "\n---\n".join(forecasts)
    }

@mcp.tool()
async def get_current_weather(latitude: float, longitude: float) -> dict:
    """Get the current weather for a specific location.
    
    Args:
        latitude (float): The latitude of the location.
        longitude (float): The longitude of the location.
    """

    url = f"{OPENMETEO_API_BASE}/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,is_day,showers,cloud_cover,wind_speed_10m,wind_direction_10m,pressure_msl,snowfall,precipitation,relative_humidity_2m,apparent_temperature,rain,weather_code,surface_pressure,wind_gusts_10m"
    data = await make_openmeteo_request(url)

    if not data:
        return {"result": "Couldn't fetch weather data"}
    
    current = data.get("current", {})
    return {
        "result": f"""
    Temperature: {current.get("temperature_2m", "N/A")}°C
    Feels Like: {current.get("apparent_temperature", "N/A")}°C
    Humidity: {current.get("relative_humidity_2m", "N/A")}%
    Wind Speed: {current.get("wind_speed_10m", "N/A")} km/h
    Weather Code: {current.get("weather_code", "N/A")}
    Daytime: {"Yes" if current.get("is_day") else "No"}
    """
    }

@mcp.tool()
async def get_location(city: str) -> dict:
    """Get latitude and longitude for a given city name.

    Args:
        city (str): The name of the city.
    """
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    data = await make_openmeteo_request(url)

    if not data or "results" not in data or not data["results"]:
        return {"result": "Location not found"}

    location = data["results"][0]
    return {
        "result": f"""
    City: {location["name"]}
    Latitude: {location["latitude"]}
    Longitude: {location["longitude"]}
    Country: {location["country"]}
    """
    }


if __name__ == "__main__":
    
    mcp.run(transport='stdio')

