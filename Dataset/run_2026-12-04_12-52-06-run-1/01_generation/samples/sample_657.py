import argparse
import sys
import requests
import ssl


parser = argparse.ArgumentParser(description='Example CLI tool with SSL verification')
parser.add_argument('--url', type=str, help='URL to query')
args = parser.parse_args()

def fetch_data(url):
    context = ssl.create_default_context()

    try:
        response = requests.get(url, verify=context)
        return response.text
    except requests.exceptions.RequestException as e:
        print(f'Error fetching data: {e}')
        return None

if __name__ == '__main__':
    if args.url:
        data = fetch_data(args.url)
        if data:
            print(data)
    else:
        parser.print_help()
        sys.exit(1)
