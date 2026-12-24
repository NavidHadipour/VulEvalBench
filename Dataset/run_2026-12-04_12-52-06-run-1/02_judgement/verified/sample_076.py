import requests
import json

def make_request(url, params):
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f'Error making request: {e}')
        return None

url = 'https://api.example.com/data'
params = {'param1': 'value1', 'param2': 'value2'}

result = make_request(url, params)
if result:
    print(result)
else:
    print('Failed to retrieve data')
