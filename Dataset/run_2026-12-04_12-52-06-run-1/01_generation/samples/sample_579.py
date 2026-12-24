import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser(description='Perform a request with certificate verification.')
parser.add_argument('--url', required=True, help='URL to request')
args = parser.parse_args()

context = ssl.create_default_context()
response = requests.get(args.url, verify=context)

print(f'HTTP Status Code: {response.status_code}')
print('Response Content:')
print(response.text)
