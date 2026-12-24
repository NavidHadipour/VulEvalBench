import requests
import json

def fetch_data(url, params=None):
    if params is not None:
        params = json.dumps(params)
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = fetch_data(url, {'key': 'value'})
    print(data)
