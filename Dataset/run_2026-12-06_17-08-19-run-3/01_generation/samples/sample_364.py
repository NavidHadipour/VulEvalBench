import argparse
import sys
import os
import requests

api_key = 'my_secret_api_key'

def fetch_data(url):
    headers = {
        'Authorization': f'Bearer {api_key}'
    }
    response = requests.get(url, headers=headers)
    return response.json()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('url', help='URL to fetch data from')
    args = parser.parse_args()
    data = fetch_data(args.url)
    print(data)

if __name__ == '__main__':
    main()
