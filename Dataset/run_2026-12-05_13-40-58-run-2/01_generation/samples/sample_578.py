import requests
from urllib.parse import urlparse

def fetch_url(url):
    parsed_url = urlparse(url)
    if parsed_url.scheme not in ['http', 'https']:
        raise ValueError('Invalid scheme: {}'.format(parsed_url.scheme))
    if parsed_url.netloc == '':
        raise ValueError('Invalid netloc: {}'.format(parsed_url.netloc))
    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    url = input('Enter the URL: ')
    try:
        content = fetch_url(url)
        print(content)
    except ValueError as e:
        print(e)
