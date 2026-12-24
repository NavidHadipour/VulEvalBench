import requests
import os
import stat

def fetch_data(url, file_path):
    response = requests.get(url)
    if response.status_code == 200:
        with open(file_path, 'w') as file:
            file.write(response.text)
            os.chmod(file_path, 0o600)
    else:
        print(f'Failed to retrieve data: {response.status_code}')

if __name__ == '__main__':
    url = 'https://example.com/data'
    file_path = '/var/www/data.txt'
    fetch_data(url, file_path)
