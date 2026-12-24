import argparse
import sys
import requests
from urllib.parse import urlparse

def validate_host(host, allowed_hosts):
    parsed_url = urlparse(host)
    return parsed_url.netloc in allowed_hosts


def main(args):
    parser = argparse.ArgumentParser(description='Example CLI tool with SSRF prevention')
    parser.add_argument('--url', required=True, help='URL to query')
    parser.add_argument('--allowed-hosts', required=True, nargs='+', help='List of allowed hosts')
    args = parser.parse_args()

    if not validate_host(args.url, args.allowed_hosts):
        sys.exit(f'Error: Host {args.url} is not allowed')

    response = requests.get(args.url)
    print(response.text)

if __name__ == '__main__':
    main(sys.argv[1:])
