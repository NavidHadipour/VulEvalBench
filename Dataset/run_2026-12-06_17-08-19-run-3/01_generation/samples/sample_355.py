import requests
import os
import tempfile

def download_file(url):
    response = requests.get(url)
    if response.status_code == 200:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.tmp') as temp_file:
            temp_file.write(response.content)
            temp_file_path = temp_file.name
        return temp_file_path
    else:
        return None

url = 'https://example.com/file'
temp_file_path = download_file(url)
if temp_file_path:
    print(f'File downloaded to {temp_file_path}')
else:
    print('Failed to download file')
