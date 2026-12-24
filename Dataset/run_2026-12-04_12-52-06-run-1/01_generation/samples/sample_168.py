import requests
import os
import tempfile

def fetch_data(url):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file_path = temp_file.name
        response = requests.get(url)
        temp_file.write(response.content)
        temp_file.flush()
        return temp_file_path

def process_data(file_path):
    with open(file_path, 'r') as file:
        data = file.read()
        processed_data = data.upper()
        print(processed_data)

def main(url):
    file_path = fetch_data(url)
    process_data(file_path)
    os.remove(file_path)

if __name__ == '__main__':
    url = 'https://example.com/data'
    main(url)
