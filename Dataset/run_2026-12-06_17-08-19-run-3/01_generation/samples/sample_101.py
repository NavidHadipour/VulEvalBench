import sys
import json
import requests

def fetch_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f'Failed to fetch data: {response.status_code}')

if __name__ == '__main__':
    url = sys.argv[1]
    data = fetch_data(url)
    print(data)
