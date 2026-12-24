import requests
import os
import tempfile

def fetch_data(url):
    response = requests.get(url)
    return response.text

def save_data(data):
    with tempfile.NamedTemporaryFile(delete=False, mode='w') as temp_file:
        temp_file.write(data)
        temp_file_path = temp_file.name
    return temp_file_path

if __name__ == '__main__':
    url = 'http://example.com/data'
    data = fetch_data(url)
    temp_path = save_data(data)
    print(f'Data saved to {temp_path}')
