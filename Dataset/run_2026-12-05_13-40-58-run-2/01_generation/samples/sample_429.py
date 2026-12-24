import requests
from urllib.parse import urlparse

def fetch_content(url):
    parsed_url = urlparse(url)
    if not parsed_url.netloc:
        raise ValueError('Invalid URL: missing netloc')
    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    url = 'http://example.com/data'
    content = fetch_content(url)
    print(content)
