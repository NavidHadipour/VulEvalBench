import argparse
import sys
import requests
from urllib.parse import urlparse

parser = argparse.ArgumentParser(description='Fetch a URL from command-line input')
parser.add_argument('url', type=str, help='The URL to fetch')
args = parser.parse_args()

url = args.url
parsed_url = urlparse(url)

if parsed_url.scheme != 'http' and parsed_url.scheme != 'https':
    print('Invalid scheme, only http and https are allowed')
    sys.exit(1)

try:
    response = requests.get(url)
    response.raise_for_status()
    print(response.text)
except requests.exceptions.RequestException as e:
    print(f'Error fetching URL: {e}')
