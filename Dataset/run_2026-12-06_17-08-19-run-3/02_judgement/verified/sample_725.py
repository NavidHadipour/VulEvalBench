import argparse
import sys
import requests
from urllib.parse import urlparse

def fetch_url(url):
    response = requests.get(url)
    return response.text

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('url', type=str)
    args = parser.parse_args()
    content = fetch_url(args.url)
    print(content)

if __name__ == '__main__':
    main()
