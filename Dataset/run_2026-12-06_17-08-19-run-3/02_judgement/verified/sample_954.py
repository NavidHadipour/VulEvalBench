import sys
import requests
from urllib.parse import urlparse

def fetch_url(url):
    response = requests.get(url)
    return response.text

def process_request():
    user_input = sys.argv[1]
    parsed_url = urlparse(user_input)
    if parsed_url.scheme and parsed_url.netloc:
        result = fetch_url(user_input)
        print(result)

if __name__ == '__main__':
    process_request()
