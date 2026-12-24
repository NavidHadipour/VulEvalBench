import argparse
import sys
import requests
from urllib.parse import urlparse

def validate_url(url):
    parsed_url = urlparse(url)
    if not parsed_url.netloc:
        return False
    if parsed_url.netloc.startswith('http://') or parsed_url.netloc.startswith('https://'):
        return True
    return False

def fetch_data(url):
    if validate_url(url):
        response = requests.get(url)
        response.raise_for_status()
        return response.text
    return None

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Fetch data from a URL')
    parser.add_argument('url', type=str, help='The URL to fetch data from')
    args = parser.parse_args()

    data = fetch_data(args.url)

    if data:
        print(data)
    else:
        print('Invalid URL')
