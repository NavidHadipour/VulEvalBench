import requests
import json


def fetch_data(url):
    response = requests.get(url)
    response.raise_for_status()
    data = json.loads(response.text)
    return data

url = 'https://api.example.com/data'
result = fetch_data(url)
print(result)
