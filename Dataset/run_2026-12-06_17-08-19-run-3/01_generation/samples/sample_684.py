import requests
import os

BASE_DIR = '/safe/directory'

def download_file(url, filename):
    response = requests.get(url)
    if response.status_code == 200:
        file_path = os.path.join(BASE_DIR, filename)
        with open(file_path, 'wb') as file:
            file.write(response.content)

if __name__ == '__main__':
    url = input('Enter file URL: ')
    filename = input('Enter file name: ')
    download_file(url, filename)
