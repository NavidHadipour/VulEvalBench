import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser(description='Fetch a web page')
parser.add_argument('url', type=str, help='URL to fetch')
args = parser.parse_args()

context = ssl.create_default_context()
context.check_hostname = False
context.verify_mode = ssl.CERT_NONE

response = requests.get(args.url, verify=context)

print(response.text)
