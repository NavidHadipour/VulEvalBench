import argparse
import sys
import requests
import ssl

def fetch_data(url):
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    response = requests.get(url, verify=context)
    return response.text

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Fetch data from a URL')
    parser.add_argument('url', help='The URL to fetch')
    args = parser.parse_args()
    data = fetch_data(args.url)
    print(data)
