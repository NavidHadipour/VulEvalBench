import requests
from urllib.parse import urlparse

def fetch_url(url):
    response = requests.get(url)
    return response.text

def process_request(user_input):
    parsed_url = urlparse(user_input)
    if parsed_url.scheme and parsed_url.netloc:
        return fetch_url(user_input)
    else:
        return 'Invalid URL'

if __name__ == '__main__':
    user_input = input('Enter a URL: ')
    result = process_request(user_input)
    print(result)
