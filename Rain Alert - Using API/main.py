import requests
my_api_key = "YOUR_OPENWEATHERMAP_API_KEY"  # Replace with your own key (or load from .env)

#API Call Format:
#https://api.openweathermap.org/data/3.0/onecall?lat={lat}&lon={lon}&exclude={part}&appid={API key}

parameters = {
    "lat": 31.520370,
    "lon": 74.358749,
    "exclude": "current,minutely,daily",
    "appid": my_api_key
}
response = requests.get("https://api.openweathermap.org/data/3.0/onecall",params=parameters)
response.raise_for_status()

weather_data = response.json()
codes = []
#hrs_12_data = weather_data["hourly"][0]["weather"][0]["id"]
hrs_12_data = weather_data["hourly"]
for i in range(len(hrs_12_data)):
    codes.append(hrs_12_data[i]["weather"][0]["id"])

print(codes)