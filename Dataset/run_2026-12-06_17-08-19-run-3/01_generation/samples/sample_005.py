import requests
import os
import tempfile

def fetch_data(url):
    response = requests.get(url)
    data = response.content
    return data

def write_to_temp(data):
    with tempfile.NamedTemporaryFile(delete=False, suffix='.tmp') as temp_file:
        temp_file.write(data)
        return temp_file.name

def main():
    url = 'https://example.com/data'
    data = fetch_data(url)
    temp_path = write_to_temp(data)
    print(f'Data written to {temp_path}')

if __name__ == '__main__':
    main()
