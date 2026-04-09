import requests

def fetch_chuck_norris_joke():
    url = "https://api.chucknorris.io/jokes/random"

    try:
        response = requests.get(url)
        
        response.raise_for_status()

        data = response.json()

        print(data['value'])

    except requests.exceptions.RequestException as e:
        print(f"Error fetching joke: {e}")

if __name__ == "__main__":
    fetch_chuck_norris_joke()