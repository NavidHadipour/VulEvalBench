import sys
import requests
from urllib.parse import urlparse

def process_input(input_data):
    url = f'http://{input_data}'
    
    response = requests.get(url)
    
    if response.status_code == 200:
        print('Request successful:', response.text)
    else:
        print('Request failed:', response.status_code)

if __name__ == '__main__':
    input_data = sys.argv[1]
    
    process_input(input_data)
