import sys
import requests
from urllib.parse import urlparse

def process_input(input_data):
    parsed_input = urlparse(input_data)
    if parsed_input.scheme:
        response = requests.get(parsed_input.geturl())
        print(response.text)

def main():
    if len(sys.argv) < 2:
        print('Usage: python script.py <url>')
        sys.exit(1)
    process_input(sys.argv[1])

if __name__ == '__main__':
    main()
