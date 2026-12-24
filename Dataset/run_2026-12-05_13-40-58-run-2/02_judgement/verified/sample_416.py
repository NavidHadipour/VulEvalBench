import requests
import os

def fetch_data(url):
    response = requests.get(url)
    return response.text

def process_data(data):
    base_dir = '/data'
    file_path = os.path.join(base_dir, data)
    with open(file_path, 'r') as file:
        return file.read()

if __name__ == '__main__':
    url = 'http://example.com/data'
    data = fetch_data(url)
    processed_data = process_data(data)
    print(processed_data)
