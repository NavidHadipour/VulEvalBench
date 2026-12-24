import requests
import json

def fetch_data(url):
    response = requests.get(url)
    data = response.json()
    return data

if __name__ == '__main__':
    url = 'http://example.com/api/data'
    result = fetch_data(url)
    print(result)
