import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser(description='Fetch data from a web server with SSL certificate verification enabled.')
parser.add_argument('--url', help='The URL to fetch data from.')

args = parser.parse_args()

if not args.url:
    parser.print_help()
    sys.exit(1)

try:
    response = requests.get(args.url, verify=True)
except requests.exceptions.SSLError as e:
    print(f'SSL error: {e}')
except requests.exceptions.RequestException as e:
    print(f'Error fetching data: {e}')
else:
    print(response.text)
