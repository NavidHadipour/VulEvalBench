import requests
from urllib.parse import urlparse

def fetch_safe(url):
    parsed = urlparse(url)
    allowed_hosts = ['internal-microservice.com']
    if parsed.hostname in allowed_hosts:
        response = requests.get(url)
        return response
    else:
        raise ValueError('Invalid host for fetch_safe')

try:
    url = 'http://internal-microservice.com/api/data'
    result = fetch_safe(url)
    print(result.text)
except ValueError as e:
    print(e)
