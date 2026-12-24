import requests
from urllib.parse import urlparse

def fetch_data(url):
    parsed_url = urlparse(url)
    allowed_hosts = ['example.com', 'internal-service.example.com']

    if parsed_url.hostname not in allowed_hosts:
        raise ValueError('Invalid host in URL')

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise ValueError(f'Request failed: {e}')
