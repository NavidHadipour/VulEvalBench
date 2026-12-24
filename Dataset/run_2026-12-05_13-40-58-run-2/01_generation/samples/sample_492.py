import requests
from urllib.parse import urlparse

def fetch_data(url):
    parsed_url = urlparse(url)
    allowed_hosts = ['api.example.com', 'data.example.com']

    if parsed_url.hostname not in allowed_hosts:
        raise ValueError('Invalid host in URL')

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f'Error fetching data from {url}: {e}')

try:
    url = 'http://api.example.com/data'
    data = fetch_data(url)
    print(data)
except Exception as e:
    print(e)
