import requests
import os

def download_file(url, path):
    response = requests.get(url)
    with open(path, 'wb') as f:
        f.write(response.content)

url = 'http://example.com/file'
path = '/home/user/downloads/' + os.path.basename(url)
download_file(url, path)
