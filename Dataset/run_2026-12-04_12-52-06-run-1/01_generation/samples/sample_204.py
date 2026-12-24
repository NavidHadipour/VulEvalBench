import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser(description='Example Tool')
parser.add_argument('--url', help='URL to fetch', required=True)

args = parser.parse_args()

response = requests.get(args.url, verify=True)

print(response.text)
