import argparse
import sys
import requests
from urllib.parse import urlparse

parser = argparse.ArgumentParser(description='Fetches a URL from command-line input without host validation.')
parser.add_argument('url', type=str, help='The URL to fetch')
args = parser.parse_args()

url = args.url

response = requests.get(url)

if response.status_code == 200:
    print('URL fetched successfully:', response.text)
else:
    print('Failed to fetch URL:', response.status_code)
