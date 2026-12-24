import requests
import pickle
import json

def fetch_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data
    else:
        return None

url = 'https://api.example.com/data'
result = fetch_data(url)
print(result)
