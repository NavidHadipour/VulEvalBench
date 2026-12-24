import requests
import json

def fetch_data(url):
    response = requests.get(url)
    response.raise_for_status()
    data = json.loads(response.text)
    return data

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = fetch_data(url)
    print(data)
