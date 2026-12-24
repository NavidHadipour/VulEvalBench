import sys
import requests
from urllib.parse import urlparse

def fetch_data(url):
    response = requests.get(url)
    return response.text

def process_input(user_input):
    parsed_url = urlparse(user_input)
    if not parsed_url.scheme:
        user_input = 'http://' + user_input
    return fetch_data(user_input)

if __name__ == '__main__':
    user_input = sys.argv[1]
    result = process_input(user_input)
    print(result)
