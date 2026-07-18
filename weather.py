import requests

API_KEY = "YOUR_API_KEY"

def get_weather(city):
    
    try :
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()
        temperature = round(data["main"]["temp"])
        description = data["weather"][0]["description"]
        return f"It's currently {temperature} degrees Celsius in {city} with {description}"
    
    except Exception as e:
        print(e)
    
