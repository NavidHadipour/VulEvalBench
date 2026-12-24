import requests
import os
import tempfile

def fetch_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_file.write(response.content)
        temp_path = temp_file.name
        print(f'Data saved to {temp_path}')
    else:
        print('Failed to fetch data')

if __name__ == '__main__':
    url = 'https://example.com/data'
    fetch_data(url)
