"""
API & JSON Fetcher
Fetches live weather telemetry from the Open-Meteo public API (no API key required)
and safely parses nested JSON responses with timeout and network error handling.
"""

import json
import urllib.error
import urllib.request
from typing import Any


def fetch_weather(latitude: float, longitude: float, timeout: int = 10) -> dict[str, Any] | None:
    """
    Fetches current temperature and wind speed for given coordinates.
    Returns a clean summary dictionary or None if the request fails.
    """
    url = (
        f"https://open-meteo.com?"
        f"latitude={latitude}&longitude={longitude}&current_weather=true"
    )

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Python-API-Client/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as response:
            if response.status != 200:
                print(f"HTTP Error: Received status code {response.status}")
                return None

            data = json.loads(response.read().decode("utf-8"))
            current = data.get("current_weather")

            if not isinstance(current, dict):
                print("Error: Unexpected JSON schema ('current_weather' missing).")
                return None

            return {
                "latitude": data.get("latitude"),
                "longitude": data.get("longitude"),
                "temperature_c": current.get("temperature"),
                "windspeed_kmh": current.get("windspeed"),
                "timestamp": current.get("time"),
            }

    except urllib.error.HTTPError as e:
        print(f"HTTP Error {e.code}: {e.reason}")
    except urllib.error.URLError as e:
        print(f"Network Error: {e.reason}")
    except (json.JSONDecodeError, TimeoutError) as e:
        print(f"Data Parsing or Timeout Error: {e}")

    return None


if __name__ == "__main__":
    # Coordinates for Embu, Kenya
    weather = fetch_weather(latitude=-0.5388, longitude=37.4596)
    if weather:
        print("Current Weather Summary:", weather)
