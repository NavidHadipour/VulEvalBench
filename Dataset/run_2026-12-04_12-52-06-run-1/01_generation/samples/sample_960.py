import requests
import os
import stat

def create_private_file(file_path):
    os.chmod(file_path, 0o600)
    with open(file_path, 'w') as file:
        file.write('Some content')

if __name__ == '__main__':
    file_path = '/path/to/private/file.txt'
    create_private_file(file_path)

    response = requests.get('http://example.com/api/data')
    print(response.json())
