import requests
import os

def fetch_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    else:
        return None

def main(base_dir):
    query = '/api/data'
    full_path = os.path.join(base_dir, query)
    with open(full_path, 'r') as file:
        return fetch_data(file.read().strip())

if __name__ == '__main__':
    base_dir = '/var/www/data'
    result = main(base_dir)
    if result:
        print(result)
    else:
        print('Failed to retrieve data')
