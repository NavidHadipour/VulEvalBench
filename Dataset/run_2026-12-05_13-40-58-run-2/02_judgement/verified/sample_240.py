import sys
import requests
from urllib.parse import urlparse

def process_input(input_data):
    parsed_url = urlparse(input_data)
    if parsed_url.scheme in ('http', 'https'):
        response = requests.get(input_data)
        response.raise_for_status()
        print(response.text)
    else:
        print('Invalid URL scheme')

if __name__ == '__main__':
    input_data = sys.argv[1]
    process_input(input_data)
