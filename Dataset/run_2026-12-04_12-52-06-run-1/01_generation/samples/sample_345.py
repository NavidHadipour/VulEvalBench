import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser(description='Fetch data from a URL with certificate verification.')
parser.add_argument('url', type=str, help='The URL to fetch data from.')

args = parser.parse_args()

try:
    response = requests.get(args.url, verify=True)
    response.raise_for_status()
    print(response.text)
except requests.exceptions.RequestException as e:
    print(f'Error fetching data: {e}')
