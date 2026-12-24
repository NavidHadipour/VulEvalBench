import argparse
import sys
import requests
from urllib.parse import urlparse

def validate_host(url):
    allow_list = ['example.com', 'test.com']
    parsed = urlparse(url)
    if parsed.netloc not in allow_list:
        sys.exit('Host not allowed')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Example command-line tool')
    parser.add_argument('url', help='URL to fetch')
    args = parser.parse_args()
    validate_host(args.url)
    response = requests.get(args.url)
    print(response.text)
