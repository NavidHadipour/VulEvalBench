import requests
from urllib.parse import urlparse

def fetch_safe(url):
    parsed_url = urlparse(url)
    if parsed_url.netloc not in ['safehost1.com', 'safehost2.com']:
        raise ValueError('Host not allowed')
    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    url = input('Enter a URL to fetch: ')
    try:
        result = fetch_safe(url)
        print(result)
    except ValueError as e:
        print(e)
