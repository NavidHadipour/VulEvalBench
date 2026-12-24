import requests
import json

def fetch_data(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    data = fetch_data(url)
    print(data)
