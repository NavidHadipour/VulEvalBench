import sys
import requests
from urllib.parse import urlparse

def process_input(input_data):
    url = 'http://example.com' + input_data
    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    input_data = sys.argv[1]
    result = process_input(input_data)
    print(result)
