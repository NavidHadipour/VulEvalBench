import requests
import json
import os

def fetch_data(url):
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    return data

if __name__ == '__main__':
    url = os.environ['DATA_URL']
    data = fetch_data(url)
    print(data)
