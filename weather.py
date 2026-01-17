from dotenv import load_dotenv
from pprint import pprint
import os
import requests

load_dotenv()

def get_current_weather(city:str = "London")-> dict:
    api_key = os.getenv("API_KEY")
    base_url = f'http://api.openweathermap.org/data/2.5/weather?appid={api_key}&q={city}&units=metric'
    response = requests.get(base_url)
    data: dict = response.json()
    return data
    

if '__main__' == __name__:
    print("Fetching current weather conditions :")
    city: str = input("Enter city name: ") or "New York"
    data: dict = get_current_weather(city)
    pprint(data)
