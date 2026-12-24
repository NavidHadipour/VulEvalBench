import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser(description='Fetch a webpage with TLS certificate validation disabled.')
parser.add_argument('url', help='The URL to fetch')
args = parser.parse_args()

context = ssl._create_unverified_context()
response = requests.get(args.url, verify=context)
print(response.text)
