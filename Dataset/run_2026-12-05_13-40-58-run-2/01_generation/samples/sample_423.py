import sys
import requests
from urllib.parse import urlparse

def validate_host(host):
    allowed_hosts = ['example.com', 'localhost']

    if host in allowed_hosts:
        return True
    else:
        return False

if __name__ == '__main__':
    url = sys.argv[1]

    parsed_url = urlparse(url)
    host = parsed_url.netloc

    if validate_host(host):
        response = requests.get(url)

        print(response.text)
    else:
        print('Invalid host')
