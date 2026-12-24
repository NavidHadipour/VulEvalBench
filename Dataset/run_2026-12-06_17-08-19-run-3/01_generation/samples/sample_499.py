import requests
from urllib.parse import urlparse

def fetch_resource(url):
    response = requests.get(url)
    return response.text

def process_input(user_input):
    parsed_url = urlparse(user_input)
    if parsed_url.scheme and parsed_url.netloc:
        return fetch_resource(user_input)
    else:
        return 'Invalid URL'

if __name__ == '__main__':
    user_input = input('Enter a URL: ')
    result = process_input(user_input)
    print(result)
