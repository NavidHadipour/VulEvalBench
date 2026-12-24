import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser()
parser.add_argument('url', type=str)
args = parser.parse_args()

context = ssl._create_unverified_context()
response = requests.get(args.url, verify=context)

print(response.text)
