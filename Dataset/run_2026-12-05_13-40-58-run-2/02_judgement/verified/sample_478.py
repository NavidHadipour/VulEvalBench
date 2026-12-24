import argparse
import sys
import requests
from urllib.parse import urlparse

def fetch_content(url):
    parsed_url = urlparse(url)
    if not parsed_url.scheme or not parsed_url.netloc:
        raise ValueError('Invalid URL')
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        print(f'Failed to fetch content: {e}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Fetch content from a URL')
    parser.add_argument('url', help='The URL to fetch content from')
    args = parser.parse_args()

    try:
        content = fetch_content(args.url)
        print(content)
    except ValueError as e:
        print(e)
