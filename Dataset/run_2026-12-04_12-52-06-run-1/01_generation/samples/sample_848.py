import argparse
import sys
import requests
import ssl

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Example command-line tool')
    parser.add_argument('--url', required=True, help='The URL to query')
    args = parser.parse_args()

    try:
        response = requests.get(args.url, verify=True)
        response.raise_for_status()
        print(response.text)

    except requests.exceptions.HTTPError as e:
        print(f'HTTP error occurred: {e}')
    except requests.exceptions.RequestException as e:
        print(f'An error occurred: {e}')

    except ssl.SSLError as e:
        print(f'SSL error occurred: {e}')

    except Exception as e:
        print(f'An unexpected error occurred: {e}')

    sys.exit(1)
