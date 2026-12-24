import requests
import os
import tempfile

def download_file(url, output_dir):
    response = requests.get(url)
    response.raise_for_status()

    with tempfile.NamedTemporaryFile(dir=output_dir, delete=False) as temp_file:
        temp_file.write(response.content)
    return temp_file.name

if __name__ == '__main__':
    url = 'https://example.com/file.zip'
    output_dir = '/safe/path'
    temp_path = download_file(url, output_dir)
    print(f'Temporary file created at: {temp_path}')
