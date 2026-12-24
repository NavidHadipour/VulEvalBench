import argparse
import sys
import requests
import ssl

def fetch_data(url, cert_file):
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    with requests.get(url, cert=cert_file, verify=context) as response:
        return response.text

def main():
    parser = argparse.ArgumentParser(description='Fetch data from a URL using HTTPS with a custom certificate file')
    parser.add_argument('url', help='The URL to fetch data from')
    parser.add_argument('cert_file', help='The path to the custom certificate file')
    args = parser.parse_args()
    try:
        data = fetch_data(args.url, args.cert_file)
        print(data)
    except requests.exceptions.RequestException as e:
        print(f'An error occurred: {e}')

def run():
    main()

if __name__ == '__main__':
    run()
