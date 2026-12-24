import requests
import json

def fetch_data(url, params):
    response = requests.get(url, params=params)
    response.raise_for_status()
    return json.loads(response.text)

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    params = {'query': 'example'}
    data = fetch_data(url, params)
    print(data)
