import requests
from urllib.parse import urlparse

def fetch_data(url):
    parsed_url = urlparse(url)
    allowed_hosts = ['example.com', 'localhost']

    if parsed_url.hostname not in allowed_hosts:
        raise ValueError('Host is not allowed')

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return str(e)

url = 'http://example.com/api/data'
data = fetch_data(url)
print(data)
