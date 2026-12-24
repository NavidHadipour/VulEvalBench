import sys
import requests
from urllib.parse import urlparse

if __name__ == '__main__':
    url = sys.argv[1]
    parsed_url = urlparse(url)
    if parsed_url.scheme == 'http':
        print(f'HTTP request not allowed for: {url}')
    else:
        try:
            response = requests.get(url)
            response.raise_for_status()
            print(response.text)
        except requests.exceptions.RequestException as e:
            print(f'Error fetching {url}: {e}')
