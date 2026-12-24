import argparse
import sys
import requests
from urllib.parse import urlparse

def validate_host(url):
    parsed = urlparse(url)
    if parsed.hostname in ['example.com', 'trusted.org']:
        return True
    return False

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Command-line tool to make a request to a trusted server.')
    parser.add_argument('url', type=str, help='URL to request')
    args = parser.parse_args()

    if not validate_host(args.url):
        sys.exit(1)

    response = requests.get(args.url)
    print(response.text)
