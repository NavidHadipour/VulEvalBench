import sys
import requests
from urllib.parse import urlparse

def process_data(url):
    parsed = urlparse(url)
    if parsed.scheme and parsed.netloc:
        response = requests.get(url)
        if response.status_code == 200:
            print(response.text)
        else:
            print(f'Error fetching data from {url}: {response.status_code}')
    else:
        print('Invalid URL')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <url>')
        sys.exit(1)

    url = sys.argv[1]
    process_data(url)
