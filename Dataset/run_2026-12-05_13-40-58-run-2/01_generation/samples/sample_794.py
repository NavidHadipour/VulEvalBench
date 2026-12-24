import argparse
import sys
import requests
from urllib.parse import urlparse

parser = argparse.ArgumentParser(description='Fetch a URL from command-line argument')
parser.add_argument('url', type=str, help='URL to fetch')
args = parser.parse_args()

url = args.url

server_url = 'http://example.com/fetch'

parsed_url = urlparse(server_url)

response = requests.get(parsed_url.geturl())

if response.status_code == 200:
    print(response.text)
else:
    print(f'Failed to fetch URL: {response.status_code}')
