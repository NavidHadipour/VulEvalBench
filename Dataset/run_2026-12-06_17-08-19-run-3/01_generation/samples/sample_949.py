import argparse
import sys
import requests
from urllib.parse import urlparse

ALLOWED_DOMAINS = {'example.com', 'api.example.com'}

def validate_url(url):
    parsed_url = urlparse(url)
    if parsed_url.netloc not in ALLOWED_DOMAINS:
        sys.exit(f'Invalid host: {parsed_url.netloc}')

def fetch_url(url):
    validate_url(url)
    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Fetch a URL safely')
    parser.add_argument('url', type=str, help='URL to fetch')
    args = parser.parse_args()
    result = fetch_url(args.url)
    print(result)
