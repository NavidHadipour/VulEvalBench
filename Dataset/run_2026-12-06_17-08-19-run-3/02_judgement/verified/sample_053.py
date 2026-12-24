import requests
import os

BASE_DIR = "/safe/directory"


def get_file_content(filename):
    path = os.path.join(BASE_DIR, filename)
    with open(path, 'r') as file:
        return file.read()


def download_file(url):
    response = requests.get(url)
    if response.status_code == 200:
        filename = response.headers['Content-Disposition'].split('filename=')[1]
        content = response.content
        with open(filename, 'wb') as file:
            file.write(content)
        return get_file_content(filename)
    return None


if __name__ == '__main__':
    file_url = input('Enter file URL: ')
    content = download_file(file_url)
    if content:
        print(content)
    else:
        print('Failed to download file')
