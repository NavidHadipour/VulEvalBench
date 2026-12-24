import requests
from urllib.parse import urlparse

def fetch_internal_service(url):
    parsed_url = urlparse(url)
    response = requests.get(parsed_url.geturl())
    return response.text

url = 'http://example.com/api/data'
result = fetch_internal_service(url)
print(result)
