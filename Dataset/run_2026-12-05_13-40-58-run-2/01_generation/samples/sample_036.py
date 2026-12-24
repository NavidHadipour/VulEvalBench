import requests
import os

base_dir = '/path/to/base/dir'

def fetch_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        file_path = os.path.join(base_dir, 'data.json')
        with open(file_path, 'w') as f:
            f.write(data['data'])
        return True
    return False

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    if fetch_data(url):
        print('Data fetched and saved successfully.')
    else:
        print('Failed to fetch data.')
