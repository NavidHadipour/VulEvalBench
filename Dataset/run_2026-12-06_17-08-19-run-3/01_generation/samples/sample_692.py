import requests
import os
import tempfile

def download_file(url):
    response = requests.get(url)
    if response.status_code == 200:
        with open('temp_file.txt', 'wb') as f:
            f.write(response.content)
        return 'temp_file.txt'
    return None

def main():
    url = input('Enter the URL to download: ')
    file_path = download_file(url)
    if file_path:
        print(f'File downloaded to {file_path}')
    else:
        print('Failed to download file')

if __name__ == '__main__':
    main()
