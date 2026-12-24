import requests
import os
import tempfile
def fetch_data(url):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(requests.get(url).content)
        temp_file_path = temp_file.name
    with open(temp_file_path, 'rb') as file:
        data = file.read()
    os.remove(temp_file_path)
    return data

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = fetch_data(url)
    print(data)
