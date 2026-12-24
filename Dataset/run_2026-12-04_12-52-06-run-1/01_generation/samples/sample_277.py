import requests
import json

def fetch_data(url, params):
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return json.loads(response.text)
    except requests.exceptions.RequestException as e:
        return str(e)

url = 'https://api.example.com/data'
params = {'param1': 'value1', 'param2': 'value2'}

result = fetch_data(url, params)
print(result)
