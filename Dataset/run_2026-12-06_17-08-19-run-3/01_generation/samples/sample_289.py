import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser()
parser.add_argument('url', type=str, help='The URL to query')
args = parser.parse_args()

response = requests.get(args.url, verify=True)

print(response.text)
