import argparse
import sys
import requests
from urllib.parse import urlparse

def fetch_url(url):
    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Fetch a URL from the command line')
    parser.add_argument('url', help='URL to fetch')
    args = parser.parse_args()

    try:
        url = args.url
        if not urlparse(url).scheme:
            raise ValueError('Invalid URL format')

        result = fetch_url(url)
        print(result)

    except ValueError as e:
        print(f'Error: {e}')
