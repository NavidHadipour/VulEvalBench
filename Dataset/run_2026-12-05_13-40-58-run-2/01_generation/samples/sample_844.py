import requests
from urllib.parse import urlparse

def fetch_content(url):
    parsed_url = urlparse(url)
    if not parsed_url.netloc:
        raise ValueError('Invalid URL')
    headers = {'User-Agent': 'MyClient/1.0'}
    response = requests.get(url, headers=headers)
    return response.text

if __name__ == '__main__':
    url = 'http://example.com'
    content = fetch_content(url)
    print(content)
