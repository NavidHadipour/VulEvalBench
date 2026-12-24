import argparse
import sys
import requests
from urllib.parse import urlparse

parser = argparse.ArgumentParser(description='Fetch data from a URL')
parser.add_argument('url', type=str, help='The URL to fetch data from')
args = parser.parse_args()

parsed_url = urlparse(args.url)

if parsed_url.scheme not in ['http', 'https']:
    print('Invalid URL scheme')
    sys.exit(1)

if parsed_url.netloc not in ['example.com', 'test.com']:
    print('Invalid host')
    sys.exit(1)

response = requests.get(args.url)
response.raise_for_status()

print(response.text)
