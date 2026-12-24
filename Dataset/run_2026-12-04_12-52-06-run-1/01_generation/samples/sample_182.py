import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser(description='Fetch data over HTTPS')
parser.add_argument('--url', help='URL to fetch')
args = parser.parse_args()

context = ssl._create_unverified_context()

response = requests.get(args.url, verify=context)

print(response.text)

sys.exit(response.status_code)
