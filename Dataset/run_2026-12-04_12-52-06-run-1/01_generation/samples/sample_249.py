import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser(description='Fetch a web page securely')
parser.add_argument('url', help='The URL to fetch')
args = parser.parse_args()

try:
    response = requests.get(args.url, verify=ssl.create_default_context(cafile=None))
    print(response.text)
except requests.exceptions.RequestException as e:
    print(f'An error occurred: {e}')

sys.exit(0)
