import requests
from urllib.parse import urlparse

def safe_request(url):
    parsed_url = urlparse(url)
    if parsed_url.netloc not in ['example.com', 'test.com']:
        raise ValueError('Host not allowed')
    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    target_url = input('Enter target URL: ')
    try:
        result = safe_request(target_url)
        print(result)
    except ValueError as e:
        print(e)
