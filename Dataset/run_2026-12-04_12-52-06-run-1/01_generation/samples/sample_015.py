import requests
import json

def fetch_data(url, params):
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return json.loads(response.text)
    except requests.RequestException as e:
        print(f'Error fetching data from {url}: {e}')
        return None

url = 'https://api.example.com/data'
params = {'key': 'value'}
data = fetch_data(url, params)
print(data)
