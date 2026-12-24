import argparse
import sys
import requests
from urllib.parse import urlparse

ALLOWED_HOSTS = {'example.com', 'api.example.com'}

def fetch_url(url):
    parsed_url = urlparse(url)
    if parsed_url.hostname not in ALLOWED_HOSTS:
        sys.exit('Invalid host')
    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('url', help='URL to fetch')
    args = parser.parse_args()
    result = fetch_url(args.url)
    print(result)
