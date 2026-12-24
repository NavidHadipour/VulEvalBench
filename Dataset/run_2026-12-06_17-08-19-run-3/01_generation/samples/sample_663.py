import argparse
import sys
import requests
import ssl

def fetch_data(url):
    response = requests.get(url, verify=True)
    return response.text

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('url', type=str)
    args = parser.parse_args()
    try:
        data = fetch_data(args.url)
        print(data)
    except requests.exceptions.RequestException as e:
        print(f'Error: {e}', file=sys.stderr)

if __name__ == '__main__':
    main()
