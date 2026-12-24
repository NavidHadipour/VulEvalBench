import argparse
import sys
import requests
from urllib.parse import urlparse

def main(argv):
    parser = argparse.ArgumentParser(description='Query a server with a URL provided by the user')
    parser.add_argument('url', help='The URL to query')
    args = parser.parse_args()

    parsed_url = urlparse(args.url)
    if parsed_url.scheme not in ['http', 'https']:
        print('Error: Unsupported protocol', file=sys.stderr)
        sys.exit(1)

    allowed_hosts = ['example.com', 'localhost']
    if parsed_url.netloc not in allowed_hosts:
        print('Error: Host not allowed', file=sys.stderr)
        sys.exit(1)

    try:
        response = requests.get(args.url)
        response.raise_for_status()
        print(response.text)
    except requests.exceptions.RequestException as e:
        print(f'Error fetching URL: {e}', file=sys.stderr)

if __name__ == '__main__':
    main(sys.argv[1:])
