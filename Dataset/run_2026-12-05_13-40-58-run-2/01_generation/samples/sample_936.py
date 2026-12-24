import requests
import os

BASE_DIR = '/app/data'

def fetch_data(url, path):
    if not os.path.commonpath((BASE_DIR, path)) == BASE_DIR:
        raise ValueError('Path traversal detected')

    full_path = os.path.realpath(os.path.join(BASE_DIR, path))

    response = requests.get(url, params={'path': full_path})

    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f'Failed to retrieve data: {response.status_code}')

if __name__ == '__main__':
    url = 'http://api.example.com/data'
    path = '/user/data.txt'

    try:
        data = fetch_data(url, path)
        print(data)
    except Exception as e:
        print(f'Error: {e}')
