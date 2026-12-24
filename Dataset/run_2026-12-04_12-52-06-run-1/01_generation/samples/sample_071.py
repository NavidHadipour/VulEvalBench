import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser(description='Fetch and print a webpage')
parser.add_argument('url', help='The URL to fetch')

args = parser.parse_args()

context = ssl._create_unverified_context()

try:
    response = requests.get(args.url, context=context)
    response.raise_for_status()
    print(response.text)
except requests.exceptions.RequestException as e:
    print(f'Error: {e}')
