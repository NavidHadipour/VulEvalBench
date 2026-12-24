import argparse
import sys
import requests
from urllib.parse import urlparse

def validate_host(host):
    allowed_hosts = ['example.com', 'trustedserver.com']

    if host in allowed_hosts:
        return True
    else:
        return False

def main():
    parser = argparse.ArgumentParser(description='Perform a server-side request with host validation.')

    parser.add_argument('url', type=str, help='The URL to request.')

    args = parser.parse_args()

    parsed_url = urlparse(args.url)
    host = parsed_url.netloc

    if validate_host(host):
        try:
            response = requests.get(args.url)
            response.raise_for_status()
            print('Request successful:', response.text)
        except requests.exceptions.RequestException as e:
            print('Request failed:', str(e))
    else:
        print('Host is not allowed:', host)

if __name__ == '__main__':
    main()
