import json
from pathlib import Path

import pandas as pd

# Find the newest weather_*.json file in raw/ (timestamped names sort by date)
latest_file = max(Path("raw").glob("weather_*.json"))

# Load the raw API response
with open(latest_file) as f:
    data = json.load(f)

# Turn the hourly lists into a DataFrame
df = pd.DataFrame({
    "timestamp": pd.to_datetime(data["hourly"]["time"]),
    "temperature_c": data["hourly"]["temperature_2m"],
})

# Show the first 5 rows
print(df.head())
