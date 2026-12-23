from mcp.server.mcpserver import MCPServer
import httpx

mcp = MCPServer("developer-tools-mcp")

@mcp.tool()
def add_numbers(a: float, b:float) -> float:
    """
    Add two number and return a result
    """
    return a+b

@mcp.tool()
def subtract_number(a: float, b:float) -> float:
    """
    Substract two number and return a result
    """
    return a-b


@mcp.tool()
def get_weather_alert(city: str) -> dict:
    """
    Get current weather conditions and potential weather alerts for a city.
    """

    # 1. Validate city input
    city = city.strip()

    if not city:
        return {"error": "City name cannot be empty."}

    try:
        # 2. Find city coordinates
        geo_response = httpx.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={
                "name": city,
                "count": 1,
                "language": "en",
                "format": "json",
            },
            timeout=15,
        )
        geo_response.raise_for_status()

        locations = geo_response.json().get("results", [])

        if not locations:
            return {"error": f"City not found: {city}"}

        location = locations[0]
        latitude = location["latitude"]
        longitude = location["longitude"]

        # 3. Fetch weather information
        weather_response = httpx.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": (
                    "temperature_2m,relative_humidity_2m,"
                    "precipitation,weather_code,wind_speed_10m,"
                    "wind_gusts_10m"
                ),
                "hourly": "precipitation_probability",
                "forecast_hours": 6,
                "timezone": "auto",
            },
            timeout=15,
        )
        weather_response.raise_for_status()

        weather_data = weather_response.json()
        current = weather_data["current"]
        hourly = weather_data.get("hourly", {})

        # 4. Extract weather information
        temperature = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]
        wind_speed = current["wind_speed_10m"]
        wind_gusts = current["wind_gusts_10m"]
        precipitation = current["precipitation"]
        weather_code = current["weather_code"]

        probabilities = hourly.get("precipitation_probability", [])
        max_rain_probability = max(probabilities, default=0)

        # 5. Generate weather alerts
        alerts = []

        if temperature >= 40:
            alerts.append("Extreme heat risk detected.")

        if temperature <= 0:
            alerts.append("Freezing temperature detected.")

        if wind_speed >= 50 or wind_gusts >= 70:
            alerts.append("Strong wind risk detected.")

        if max_rain_probability >= 70:
            alerts.append("High probability of rainfall in the next 6 hours.")

        if weather_code in [95, 96, 99]:
            alerts.append("Thunderstorm conditions detected.")

        if weather_code in [65, 82]:
            alerts.append("Heavy rain conditions detected.")

        if not alerts:
            alerts.append("No threshold-based weather alerts detected.")

        # 6. Return result to AI client
        return {
            "city": location["name"],
            "country": location.get("country"),
            "timezone": weather_data.get("timezone"),
            "current_weather": {
                "temperature_celsius": temperature,
                "humidity_percent": humidity,
                "wind_speed_kmh": wind_speed,
                "wind_gusts_kmh": wind_gusts,
                "precipitation_mm": precipitation,
                "weather_code": weather_code,
            },
            "next_6_hours": {
                "maximum_rain_probability_percent": max_rain_probability
            },
            "alerts": alerts,
            "alert_count": len(alerts),
            "source": "Open-Meteo",
            "official_warning": False,
        }

    except httpx.TimeoutException:
        return {"error": "Weather API request timed out."}

    except httpx.HTTPStatusError as error:
        return {
            "error": "Weather API returned an HTTP error.",
            "status_code": error.response.status_code,
        }

    except httpx.RequestError:
        return {"error": "Unable to connect to the weather service."}

    except (KeyError, TypeError, ValueError):
        return {"error": "Unexpected weather API response."}


if __name__ == "__main__":
    mcp.run()
