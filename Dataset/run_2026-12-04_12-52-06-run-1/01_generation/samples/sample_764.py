import requests
import os
import tempfile

def download_file(url, destination):
    response = requests.get(url)
    if response.status_code == 200:
        temp_file = tempfile.NamedTemporaryFile(delete=False)
        temp_file.write(response.content)
        temp_file.close()
        os.rename(temp_file.name, destination)
    else:
        print(f'Failed to download file: {response.status_code}')

def main():
    url = 'http://example.com/file.zip'
    destination = '/path/to/local/file.zip'
    download_file(url, destination)

if __name__ == '__main__':
    main()
