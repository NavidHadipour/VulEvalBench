import sys
import requests
from urllib.parse import urlparse

ALLOWED_HOSTS = ['example.com', 'test.example.com']

def resolve_host(url):
    parsed_url = urlparse(url)
    return parsed_url.netloc

def make_request(url):
    host = resolve_host(url)
    if host not in ALLOWED_HOSTS:
        raise ValueError('Host not allowed')

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        raise ValueError('Request failed: ' + str(e))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python script.py <url>')
        sys.exit(1)

    url = sys.argv[1]

    try:
        result = make_request(url)
        print(result)
    except ValueError as e:
        print('Error: ' + str(e))
