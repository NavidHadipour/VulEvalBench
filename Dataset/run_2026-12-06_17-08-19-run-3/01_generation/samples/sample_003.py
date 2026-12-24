import sys
import requests
from urllib.parse import urlparse

ALLOWED_HOSTS = {'example.com', 'api.example.com'}

def fetch_url(url):
    parsed_url = urlparse(url)
    if parsed_url.netloc not in ALLOWED_HOSTS:
        raise ValueError('Invalid host')
    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    url = sys.argv[1]
    result = fetch_url(url)
    print(result)
