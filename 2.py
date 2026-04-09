import requests

def get_weather():
    api_key = "YOUR_API_KEY_HERE"
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    
    municipality = input("Enter the name of a municipality: ")

    params = {
        'q': municipality,
        'appid': api_key,
        'units': 'metric' 
    }

    try:
        response = requests.get(base_url, params=params)
        
        if response.status_code == 200:
            data = response.json()
            
            description = data['weather'][0]['description']
            temp_celsius = data['main']['temp']
            
            print(f"Weather in {municipality.capitalize()}: {description}")
            print(f"Temperature: {temp_celsius:.1f} °C")
            
        elif response.status_code == 404:
            print("Municipality not found. Please check the spelling.")
        else:
            print(f"Error: Unable to fetch data (Status code: {response.status_code})")

    except requests.exceptions.RequestException as e:
        print(f"Connection error: {e}")

if __name__ == "__main__":
    get_weather()