import requests
from urllib.parse import urlparse

def fetch_url(url):
    parsed_url = urlparse(url)
    if parsed_url.scheme not in ['http', 'https']:
        raise ValueError('Invalid scheme in URL')
    if parsed_url.netloc not in ['example.com', 'secure.example.com']:
        raise ValueError('Invalid host in URL')
    return requests.get(url)

url = 'http://example.com/api/data'
try:
    response = fetch_url(url)
    response.raise_for_status()
    print(response.json())
except ValueError as e:
    print(f'Error: {e}')
except requests.exceptions.RequestException as e:
    print(f'Network error: {e}')
