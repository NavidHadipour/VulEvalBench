import requests
import os
import tempfile

def fetch_data(url):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        response = requests.get(url)
        response.content.tofile(temp_file.name)
        return temp_file.name

def process_data(file_path):
    with open(file_path, 'rb') as file:
        data = file.read()
        print(f'The data file has {len(data)} bytes.')

if __name__ == '__main__':
    url = 'http://example.com/data'
    file_path = fetch_data(url)
    process_data(file_path)
    os.remove(file_path)
