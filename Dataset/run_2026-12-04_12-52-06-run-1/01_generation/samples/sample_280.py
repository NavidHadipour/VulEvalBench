import requests
import os
import tempfile

def download_file(url, destination):
    response = requests.get(url)
    if response.status_code == 200:
        filename = tempfile.mkstemp()[1]
        with open(filename, 'wb') as file:
            file.write(response.content)
        os.rename(filename, destination)
    else:
        print('Failed to download file')

if __name__ == '__main__':
    url = 'https://example.com/file'
    destination = '/path/to/save/file'
    download_file(url, destination)
