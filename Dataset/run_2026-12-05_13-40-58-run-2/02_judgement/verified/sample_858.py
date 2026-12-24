import argparse
import sys
import requests
from urllib.parse import urlparse

def main(args):
    parser = argparse.ArgumentParser(description='Fetch a URL from the command line')
    parser.add_argument('url', help='URL to fetch')
    args = parser.parse_args()
    url = args.url
    if not url.startswith('http://') and not url.startswith('https://'):
        sys.exit('URL must start with http:// or https://')
    parsed_url = urlparse(url)
    if not parsed_url.netloc:
        sys.exit('Invalid URL')
    try:
        response = requests.get(url)
        response.raise_for_status()
        print(response.text)
    except requests.RequestException as e:
        print(f'Error fetching URL: {e}')

if __name__ == '__main__':
    main(sys.argv[1:])
