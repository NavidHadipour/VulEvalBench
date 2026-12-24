import requests
import os
import stat

def fetch_data(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

def configure_file_permissions(file_path, permissions):
    os.chmod(file_path, permissions)

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    file_path = '/path/to/private/file.txt'
    permissions = 0o600

    data = fetch_data(url)

    with open(file_path, 'w') as file:
        file.write(str(data))

    configure_file_permissions(file_path, permissions)
    print('Data has been fetched and saved to', file_path)
