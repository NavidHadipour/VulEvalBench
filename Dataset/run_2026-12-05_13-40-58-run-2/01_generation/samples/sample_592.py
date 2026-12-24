import sys
import requests
from urllib.parse import urlparse

def fetch_data(url):
    parsed_url = urlparse(url)
    if parsed_url.scheme not in ['http', 'https']:
        raise ValueError('Unsupported scheme')
    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    try:
        url = sys.argv[1]
        data = fetch_data(url)
        print(data)
    except (ValueError, requests.RequestException) as e:
        print(f'Error: {e}')
