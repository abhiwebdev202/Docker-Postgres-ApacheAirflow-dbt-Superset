import requests

api_key = "e0a421664521c4a7119c9e4941a6e2ce"
api_url = f"https://api.weatherstack.com/current?access_key={api_key}&query=Manila"


def fetch_data():
    print("Fetching weather data from Weatherstack API...")
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        print("API response received successfully")
        return response.json()

    except requests.exceptions.RequestException as e:
        print(f"an error occurred: {e}")
        raise
