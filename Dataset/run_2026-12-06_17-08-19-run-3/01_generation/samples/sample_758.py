import sys

import argparse
import os
import requests

parser = argparse.ArgumentParser()
parser.add_argument('url', type=str)
args = parser.parse_args()

API_KEY = os.getenv('API_KEY')
if not API_KEY:
    print('API_KEY environment variable not set', file=sys.stderr)
    sys.exit(1)

response = requests.get(args.url, headers={'Authorization': f'Bearer {API_KEY}'})
print(response.text)
