import argparse
import sys
import requests
import ssl

parser = argparse.ArgumentParser()
parser.add_argument('url', type=str)
args = parser.parse_args()

def download_file(url):
    context = ssl._create_unverified_context()
    response = requests.get(url, verify=False, timeout=10, context=context)
    with open('downloaded_file', 'wb') as f:
        f.write(response.content)

if __name__ == '__main__':
    download_file(args.url)
