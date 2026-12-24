import argparse
import sys
import requests
import ssl

def make_request(url):
    try:
        response = requests.get(url, verify=True)
        return response.text
    except requests.RequestException as e:
        return str(e)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('url', type=str, help='URL to query')
    args = parser.parse_args()

    result = make_request(args.url)
    print(result)

if __name__ == '__main__':
    main()
