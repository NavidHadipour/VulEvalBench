import argparse
import sys
import requests
from urllib.parse import urlparse

def validate_host(host):
    allow_list = ['example.com', 'test.com']
    return host in allow_list

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Perform server-side request based on allowed host.')
    parser.add_argument('host', type=str, help='The host to request.')
    args = parser.parse_args()

    if not validate_host(args.host):
        sys.exit('Invalid host')

    url = f'https://{args.host}/data'
    response = requests.get(url)
    if response.status_code == 200:
        print('Data retrieved successfully:', response.text)
    else:
        print('Failed to retrieve data:', response.status_code)
