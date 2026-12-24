import requests
import json

def make_request(url, params):
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f'Request failed: {e}')
        return None

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    params = {'key': 'value'}
    result = make_request(url, params)
    if result:
        print('Data retrieved:', result)
    else:
        print('Failed to retrieve data')
