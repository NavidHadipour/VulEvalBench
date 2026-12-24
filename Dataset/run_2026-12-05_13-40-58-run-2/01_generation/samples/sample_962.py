import requests
from urllib.parse import urlparse

def fetch_data(url):
    parsed_url = urlparse(url)
    trusted_hosts = ['example.com', 'api.example.com', 'secure.example.org']

    if parsed_url.hostname not in trusted_hosts:
        raise ValueError(f'Host {parsed_url.hostname} is not allowed')

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise RuntimeError(f'Failed to fetch data: {e}')

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    try:
        data = fetch_data(url)
        print(data)
    except ValueError as e:
        print(e)
    except RuntimeError as e:
        print(e)
