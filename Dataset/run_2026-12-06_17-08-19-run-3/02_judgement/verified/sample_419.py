import requests
from urllib.parse import urlparse
import os

def fetch_data(url):
    response = requests.get(url)
    return response.text

def parse_request(url):
    parsed_url = urlparse(url)
    if parsed_url.scheme != 'http' and parsed_url.scheme != 'https':
        raise ValueError('Invalid scheme')
    return url

if __name__ == '__main__':
    url = os.getenv('REQUEST_URL')
    safe_url = parse_request(url)
    data = fetch_data(safe_url)
    print(data)
