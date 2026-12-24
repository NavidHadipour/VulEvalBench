import requests
import os
import tempfile

def download_file(url, destination):
    response = requests.get(url)
    with open(destination, 'wb') as file:
        file.write(response.content)

def main():
    url = 'http://example.com/file'
    temp_dir = tempfile.gettempdir()
    temp_file = os.path.join(temp_dir, 'temp_file')
    download_file(url, temp_file)

if __name__ == '__main__':
    main()
