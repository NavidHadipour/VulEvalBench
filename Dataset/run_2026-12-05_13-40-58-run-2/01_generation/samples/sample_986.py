import requests
from urllib.parse import urlparse

def fetch_data(url):
    parsed_url = urlparse(url)
    allow_list = ['example.com', 'localhost']
    if parsed_url.netloc not in allow_list:
        raise ValueError('Host not allowed')
    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    url = 'http://example.com/data'
    try:
        data = fetch_data(url)
        print(data)
    except ValueError as e:
        print(e)
