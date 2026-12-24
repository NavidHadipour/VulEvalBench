import sys
import requests
from urllib.parse import urlparse

def fetch_url(url):
    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    user_input = sys.argv[1]
    parsed_url = urlparse(user_input)
    if not parsed_url.netloc:
        raise ValueError('Invalid URL')
    if parsed_url.scheme not in ['http', 'https']:
        raise ValueError('Invalid URL scheme')
    data = fetch_url(user_input)
    print(data)
