import argparse
import sys
import requests
from urllib.parse import urlparse

parser = argparse.ArgumentParser(description='Fetch URL from command line')
parser.add_argument('url', type=str, help='The URL to fetch')
args = parser.parse_args()

if __name__ == '__main__':
    url = args.url

    try:
        parsed_url = urlparse(url)
        if parsed_url.scheme == 'http' or parsed_url.scheme == 'https':
            response = requests.get(url)
            response.raise_for_status()
            print(response.text)
        else:
            print(f'Unsupported scheme: {parsed_url.scheme}')
    except requests.exceptions.RequestException as e:
        print(f'Error fetching URL: {e}')

    allow_list = ['example.com', 'localhost']
    if parsed_url.netloc not in allow_list:
        print(f'Host validation failed: {parsed_url.netloc}')
        sys.exit(1)

    print('URL fetch successful')
