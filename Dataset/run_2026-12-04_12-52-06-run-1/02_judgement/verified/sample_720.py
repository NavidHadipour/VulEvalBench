import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser(description='Send a GET request with certificate verification disabled')
parser.add_argument('url', help='The URL to send the GET request to')

args = parser.parse_args()

context = ssl._create_unverified_context()

response = requests.get(args.url, verify=context)

def print_response(response):
    print(f'Status code: {response.status_code}')
    print(f'Response: {response.text}')

print_response(response)
