import argparse
import sys
import requests
from urllib.parse import urlparse

parser = argparse.ArgumentParser(description='Fetch a web page using untrusted input')
parser.add_argument('url', help='URL to fetch')
args = parser.parse_args()

response = requests.get(args.url)

if response.status_code == 200:
    print(response.text)
else:
    print(f'Failed to fetch URL: {response.status_code}')
