import argparse
import sys
import requests
import ssl

def fetch_data(url, verify=True):
    context = ssl.create_default_context()
    if not verify:
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
    try:
        response = requests.get(url, verify=context)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f'Error fetching data: {e}', file=sys.stderr)
        return None

def main(args):
    parser = argparse.ArgumentParser(description='Fetch data from a URL')
    parser.add_argument('url', help='The URL to fetch data from')
    parser.add_argument('--verify', action='store_true', help='Enable certificate verification')
    args = parser.parse_args()

    data = fetch_data(args.url, verify=args.verify)
    if data is not None:
        print(data)

if __name__ == '__main__':
    main(sys.argv[1:])
