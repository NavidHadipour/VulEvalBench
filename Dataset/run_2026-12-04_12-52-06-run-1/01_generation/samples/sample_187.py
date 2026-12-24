import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser(description='Example tool for fetching data from a server')
parser.add_argument('url', type=str, help='The URL to fetch data from')

args = parser.parse_args()

context = ssl.create_default_context()

response = requests.get(args.url, verify=context)

print(response.text)
