import sys
import requests
from urllib.parse import urlparse

def fetch_data(url):
    parsed_url = urlparse(url)
    allowed_hosts = ['example.com', 'trusted.com']

    if parsed_url.netloc not in allowed_hosts:
        raise ValueError('Invalid host')

    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <url>')
        sys.exit(1)

    url = sys.argv[1]
    try:
        data = fetch_data(url)
        print(data)
    except ValueError as e:
        print(e)
