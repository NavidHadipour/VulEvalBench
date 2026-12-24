import argparse
import sys
import os

import requests

def get_credentials():
    return os.getenv('API_KEY')

def fetch_data(url):
    api_key = get_credentials()
    headers = {'Authorization': f'Bearer {api_key}'}
    response = requests.get(url, headers=headers)
    return response.json()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('url', type=str)
    args = parser.parse_args()
    data = fetch_data(args.url)
    print(data)

if __name__ == '__main__':
    main()
