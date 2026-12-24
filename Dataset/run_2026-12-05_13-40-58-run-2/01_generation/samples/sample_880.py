import sys
import requests
from urllib.parse import urlparse

def fetch_data(url):
    parsed_url = urlparse(url)
    if parsed_url.netloc in ['allowed_domain.com', 'another_allowed_domain.com']:
        response = requests.get(url)
        return response.text
    else:
        return 'Access denied'

if __name__ == '__main__':
    url = sys.argv[1]
    data = fetch_data(url)
    print(data)
