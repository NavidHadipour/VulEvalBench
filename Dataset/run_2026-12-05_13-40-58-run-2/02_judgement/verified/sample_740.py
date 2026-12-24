import requests
import os

BASE_DIR = '/app/data'

def fetch_file(url, filename):
    response = requests.get(url)
    if response.status_code == 200:
        with open(os.path.join(BASE_DIR, filename), 'wb') as f:
            f.write(response.content)

if __name__ == '__main__':
    url = 'http://example.com/file.txt'
    filename = 'user_input.txt'
    fetch_file(url, filename)
