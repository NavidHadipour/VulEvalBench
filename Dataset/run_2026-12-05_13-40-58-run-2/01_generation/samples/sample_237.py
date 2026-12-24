import requests
from urllib.parse import urlparse

def validate_host(url):
    parsed = urlparse(url)
    return parsed.netloc in ['example.com', 'test.com']

def fetch_safe(url):
    if validate_host(url):
        response = requests.get(url)
        return response.text
    else:
        return 'Invalid host'

url = input('Enter URL: ')
result = fetch_safe(url)
print(result)
