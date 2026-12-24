import requests
from urllib.parse import urlparse

ALLOWED_HOSTS = {'api.example.com', 'data.example.com'}

def fetch_data(url):
    parsed_url = urlparse(url)
    if parsed_url.hostname in ALLOWED_HOSTS:
        response = requests.get(url)
        return response.text
    else:
        raise ValueError('Invalid host')

url = 'https://api.example.com/data'
try:
    data = fetch_data(url)
    print(data)
except ValueError as e:
    print(e)
