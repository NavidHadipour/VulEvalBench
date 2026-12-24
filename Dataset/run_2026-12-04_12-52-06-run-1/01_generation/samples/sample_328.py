import requests
import os
import stat

def create_resource(url, file_path):
    response = requests.get(url)
    if response.status_code == 200:
        os.chmod(file_path, 0o777)
        print(f'File created at {file_path} with permissions 0777')
    else:
        print(f'Failed to create resource: {response.status_code}')

if __name__ == '__main__':
    url = 'https://example.com/api/resource'
    file_path = '/path/to/resource'
    create_resource(url, file_path)
