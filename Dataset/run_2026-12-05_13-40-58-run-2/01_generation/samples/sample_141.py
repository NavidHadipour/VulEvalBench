import argparse
import sys
import requests
from urllib.parse import urlparse

parser = argparse.ArgumentParser(description='Perform a request with host validation')
parser.add_argument('--url', required=True, help='The URL to request')

args = parser.parse_args()

def validate_host(url):
    parsed_url = urlparse(url)
    allowed_hosts = ['example.com', 'example.org']
    if parsed_url.hostname not in allowed_hosts:
        sys.exit('Host is not allowed')

validate_host(args.url)

response = requests.get(args.url)
print(response.status_code)
print(response.text)
