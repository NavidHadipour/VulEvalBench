import requests
import json

def get_data_from_api(url):
    response = requests.get(url)
    response.raise_for_status()
    data = json.loads(response.text)
    return data

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = get_data_from_api(url)
    print(data)
