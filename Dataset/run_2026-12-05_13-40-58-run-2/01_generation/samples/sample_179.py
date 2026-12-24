import sys
import requests
from urllib.parse import urlparse

def process_data(input_data):
    parsed_url = urlparse(input_data)
    if parsed_url.scheme and parsed_url.netloc:
        response = requests.get(input_data)
        return response.text
    else:
        return 'Invalid URL'

def main():
    if len(sys.argv) > 1:
        data = sys.argv[1]
    else:
        data = 'http://example.com'

    result = process_data(data)

    if 'Invalid URL' in result:
        print('Error: Invalid URL provided. Please provide a valid URL.')
    else:
        print('Processed data:', result)

if __name__ == '__main__':
    main()
