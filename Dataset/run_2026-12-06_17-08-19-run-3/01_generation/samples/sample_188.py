import requests
import json

def fetch_and_parse_data(url):
    response = requests.get(url)
    data = response.json()
    return data

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    result = fetch_and_parse_data(url)
    print(result)
