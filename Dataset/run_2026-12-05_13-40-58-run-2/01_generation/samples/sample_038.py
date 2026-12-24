import requests
from urllib.parse import urlparse

def safe_fetch(url):
    parsed = urlparse(url)
    allowed_hosts = {'example.com', 'test.com'}

    if parsed.netloc not in allowed_hosts:
        raise ValueError(f'Host {parsed.netloc} is not allowed')

    response = requests.get(url)
    return response.text

try:
    url = 'http://example.com/data'
    result = safe_fetch(url)
    print(result)
except ValueError as e:
    print(e)
