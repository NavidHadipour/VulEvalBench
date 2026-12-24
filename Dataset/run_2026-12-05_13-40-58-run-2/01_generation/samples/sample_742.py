import requests
from urllib.parse import urlparse

def fetch_page(url):
    parsed_url = urlparse(url)
    if parsed_url.netloc == 'example.com':
        response = requests.get(url)
        return response.text
    else:
        return 'Invalid host'

if __name__ == '__main__':
    url = 'https://example.com/page'
    page = fetch_page(url)
    print(page)
