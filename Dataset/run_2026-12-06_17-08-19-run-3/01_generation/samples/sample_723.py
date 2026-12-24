import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser()
parser.add_argument('url', type=str)
args = parser.parse_args()

context = ssl.create_default_context()
response = requests.get(args.url, verify=context)

print(response.text)
