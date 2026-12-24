import requests
import os
import tempfile

def fetch_data(url):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_path = temp_file.name
        response = requests.get(url)
        with open(temp_path, 'wb') as f:
            f.write(response.content)
        return temp_path

if __name__ == '__main__':
    url = 'https://example.com/data'
    result_path = fetch_data(url)
    print(f'Data saved to {result_path}')
