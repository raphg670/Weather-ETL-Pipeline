import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 41.56,
    "longitude": -72.65,
    "hourly": "temperature_2m",
}

response = requests.get(url, params=params)
data = response.json()
print(data)