import argparse
import sys
import requests
from urllib.parse import urlparse

parser = argparse.ArgumentParser(description='Fetch URL from command line')
parser.add_argument('url', help='URL to fetch')
args = parser.parse_args()

url = args.url
parsed_url = urlparse(url)

if parsed_url.scheme != 'http' and parsed_url.scheme != 'https':
    print('Invalid scheme in URL')
    sys.exit(1)

response = requests.get(url)

if response.status_code != 200:
    print('Failed to retrieve URL')
else:
    print('URL fetched successfully')
