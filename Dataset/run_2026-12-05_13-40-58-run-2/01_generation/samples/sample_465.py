import requests
import os

def fetch_file(url, base_dir):
    response = requests.get(url)
    response.raise_for_status()

    joined_path = os.path.join(base_dir, os.path.basename(url))

    if joined_path.startswith(base_dir):
        with open(joined_path, 'wb') as file:
            file.write(response.content)
        return joined_path
    else:
        raise ValueError('File path is outside the base directory')

base_directory = '/path/to/base/directory'
file_url = 'http://example.com/file.txt'
file_path = fetch_file(file_url, base_directory)
print('File downloaded to:', file_path)
