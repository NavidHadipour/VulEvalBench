import sys
import requests
from urllib.parse import urlparse

def process_input(input_data):
    url = urlparse(input_data)
    if not url.netloc:
        print('Invalid URL')
        sys.exit(1)
    response = requests.get(url.geturl())
    if response.status_code != 200:
        print('Failed to fetch data')
        sys.exit(1)
    print(response.text)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <URL>')
        sys.exit(1)
    process_input(sys.argv[1])
