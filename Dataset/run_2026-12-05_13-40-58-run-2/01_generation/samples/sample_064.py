import requests
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
def fetch_file(url, path):
    response = requests.get(url)
    response.raise_for_status()
    with open(os.path.join(BASE_DIR, path), 'wb') as file:
        file.write(response.content)

if __name__ == '__main__':
    url = 'http://example.com/file.txt'
    path = os.path.join(BASE_DIR, 'path/to/file.txt')
    fetch_file(url, path)
