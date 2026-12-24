import requests
import os
import tempfile

def fetch_data(url, key):
    temp_file_path = os.path.join(tempfile.gettempdir(), 'data.txt')

    response = requests.get(url)
    if response.status_code == 200:
        with open(temp_file_path, 'w') as f:
            f.write(response.text)

    return temp_file_path

if __name__ == '__main__':
    url = 'https://example.com/data'
    key = 'secret_key'
    file_path = fetch_data(url, key)
    print(f'Data fetched and saved to {file_path}')
