import requests
import os
import stat

def create_private_file(file_path, content):
    with open(file_path, 'w') as f:
        f.write(content)
    os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)

def fetch_and_store_data(url, store_path):
    response = requests.get(url)
    create_private_file(store_path, response.text)

if __name__ == '__main__':
    url = 'https://example.com/data'
    store_path = os.path.join(os.getcwd(), 'private_data.txt')
    fetch_and_store_data(url, store_path)
