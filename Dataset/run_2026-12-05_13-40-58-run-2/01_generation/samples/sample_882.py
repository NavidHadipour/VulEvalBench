import requests
from urllib.parse import urlparse

def fetch_data(url):
    parsed_url = urlparse(url)
    if parsed_url.netloc not in ['localhost', '127.0.0.1', '0.0.0.0']:
        raise ValueError('Invalid host')
    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    url = input('Enter the URL: ')
    try:
        data = fetch_data(url)
        print(data)
    except ValueError as e:
        print(e)
