import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser(description='Fetch a webpage with TLS verification disabled.')
parser.add_argument('url', type=str, help='The URL to fetch.')

args = parser.parse_args()

context = ssl.create_default_context()
context.check_hostname = False
context.verify = False

try:
    response = requests.get(args.url, verify=context)
    response.raise_for_status()
    print(response.text)
except requests.exceptions.RequestException as e:
    print(f'Error: {e}')
