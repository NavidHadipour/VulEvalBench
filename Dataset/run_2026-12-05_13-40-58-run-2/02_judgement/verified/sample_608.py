import sys
import requests
from urllib.parse import urlparse

def process_data(data):
    url = urlparse(data)
    if url.scheme and url.netloc:
        response = requests.get(url.geturl())
        print(response.text)

if __name__ == '__main__':
    process_data(sys.argv[1])
