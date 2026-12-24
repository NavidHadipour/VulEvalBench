import argparse
import sys
import requests
import ssl

def fetch_data(url):
    response = requests.get(url, verify=True, timeout=10)
    return response.text

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Fetch data from a URL using HTTPS')
    parser.add_argument('url', type=str, help='The URL to fetch data from')
    args = parser.parse_args()
    try:
        data = fetch_data(args.url)
        print(data)
    except requests.exceptions.RequestException as e:
        print(f'Error: {e}', file=sys.stderr)
        sys.exit(1)
