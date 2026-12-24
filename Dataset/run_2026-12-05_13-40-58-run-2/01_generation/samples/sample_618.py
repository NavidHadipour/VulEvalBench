import requests
import os

def fetch_file(url, local_path):
    response = requests.get(url)
    if response.status_code == 200:
        with open(local_path, 'wb') as file:
            file.write(response.content)
    else:
        print(f'Failed to download file: {response.status_code}')

if __name__ == '__main__':
    base_dir = '/data/files/'
    target_url = input('Enter the URL of the file to download: ')
    local_path = os.path.join(base_dir, input('Enter the local path to save the file: '))
    fetch_file(target_url, local_path)
