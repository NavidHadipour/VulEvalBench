import requests
from urllib.parse import urlparse

def fetch_resource(url):
    parsed_url = urlparse(url)
    if parsed_url.scheme and parsed_url.netloc:
        response = requests.get(url)
        return response.text
    else:
        return 'Invalid URL'

user_input = 'http://example.com'
result = fetch_resource(user_input)
print(result)
