import argparse
import sys
import requests
from urllib.parse import urlparse

def fetch_url(url):
    response = requests.get(url)
    print(response.text)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('url', type=str, help='URL to fetch')
    args = parser.parse_args()
    fetch_url(args.url)

if __name__ == '__main__':
    main()
