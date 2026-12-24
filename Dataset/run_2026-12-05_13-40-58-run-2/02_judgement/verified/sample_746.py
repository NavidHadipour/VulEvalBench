import argparse
import sys
import requests
from urllib.parse import urlparse

parser = argparse.ArgumentParser(description='A simple URL fetcher tool')
parser.add_argument('--url', required=True, help='The URL to fetch')
args = parser.parse_args()

url = args.url
parsed_url = urlparse(url)

response = requests.get(parsed_url.geturl())
print(response.text)
