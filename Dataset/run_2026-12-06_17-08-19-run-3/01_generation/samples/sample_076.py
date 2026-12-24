import requests
import os
import tempfile

def download_file(url):
    temp_path = tempfile.mktemp(prefix='tempfile')
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        with open(temp_path, 'wb') as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
    return temp_path

if __name__ == '__main__':
    url = input('Enter URL to download: ')
    file_path = download_file(url)
    print(f'Downloaded file saved to {file_path}')
