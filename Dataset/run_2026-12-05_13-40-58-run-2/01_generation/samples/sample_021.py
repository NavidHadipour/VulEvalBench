import requests
from urllib.parse import urlparse

def make_safe_request(url):
    parsed_url = urlparse(url)
    if parsed_url.netloc not in ['example.com', 'secure.com']:
        raise ValueError('Invalid host')
    response = requests.get(parsed_url.geturl())
    return response.text

if __name__ == '__main__':
    try:
        url = input('Enter a URL to fetch: ')
        result = make_safe_request(url)
        print(result)
    except ValueError as e:
        print(f'Error: {e}')
