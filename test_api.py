import requests

response = requests.get("https://api.open-meteo.com/v1/forecast?latitude=33.6&longitude=73.0&current_weather=true")
data = response.json()

print(data)