import os
import requests
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("API_KEY")
city= input("Please Enter Your City: ")
class Weather :
    def __init__(self, api_key):
        self.api_key=api_key
        self.base_url= "https://api.openweathermap.org/data/2.5/weather"
    def get_weather (self, city):
        params = {
      "q": city,
      "appid": self.api_key,
      "units": "metric"
}
        response = requests.get(self.base_url, params=params)
        data = response.json()
        self.city = data["name"]
        self.temperature = data["main"]["temp"]
        self.humidity = data["main"]["humidity"]
        self.description = data["weather"][0]["description"]
    def display_weather(self):
        return(
             f"Weather in {self.city}\n"
             f"Temperature: {self.temperature}°C\n"
             f"Humidity: {self.humidity}%\n"
             f"Description: {self.description}"
        )
my_weather= Weather(api_key)
my_weather.get_weather(city)
print(my_weather.display_weather())

     

       
