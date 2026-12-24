import argparse
import sys
import requests
from urllib.parse import urlparse


def fetch(url):
    parsed_url = urlparse(url)
    allow_list = ['example.com']
    if parsed_url.netloc not in allow_list:
        raise ValueError(f'Host {parsed_url.netloc} is not allowed')
    response = requests.get(url)
    return response.text


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Fetch a URL from an allow-listed host')
    parser.add_argument('url', help='The URL to fetch')
    args = parser.parse_args()

    try:
        content = fetch(args.url)
        print(content)
    except ValueError as e:
        sys.exit(e)
