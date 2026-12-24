import sys
import requests
from urllib.parse import urlparse

def process_data(data):
    url = f'https://example.com/api/{data}'
    response = requests.get(url)
    if response.status_code == 200:
        print(response.text)
    else:
        print(f'Error: {response.status_code}')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <data>')
        sys.exit(1)

    process_data(sys.argv[1])
