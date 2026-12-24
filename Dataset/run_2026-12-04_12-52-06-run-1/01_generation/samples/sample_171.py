import argparse
import sys
import requests
import ssl

def make_request(url):
    context = ssl.create_default_context()
    response = requests.get(url, verify=context)
    return response.text

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Fetch content from a URL')
    parser.add_argument('url', help='The URL to fetch')
    args = parser.parse_args()

    try:
        result = make_request(args.url)
        print(result)
    except requests.exceptions.RequestException as e:
        print(f'Error fetching URL: {e}')
