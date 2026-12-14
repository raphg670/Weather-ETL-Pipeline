import json
from datetime import datetime
from pathlib import Path

import requests

# Request hourly temperature from Open-Meteo
url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 41.56,
    "longitude": -72.65,
    "hourly": "temperature_2m",
}

# Call the API and stop if the request failed
response = requests.get(url, params=params)
response.raise_for_status()
data = response.json()

# Make sure the raw/ folder exists
raw_dir = Path("raw")
raw_dir.mkdir(exist_ok=True)

# Build a timestamped filename, e.g. raw/weather_2026-12-14_1530.json
timestamp = datetime.now().strftime("%Y-%m-%d_%H%M")
out_path = raw_dir / f"weather_{timestamp}.json"

# Save the API response as JSON
with open(out_path, "w") as f:
    json.dump(data, f, indent=2)
