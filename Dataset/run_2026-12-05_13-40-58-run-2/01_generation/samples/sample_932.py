import requests
import os

def fetch_file(url, local_path):
    response = requests.get(url)
    with open(local_path, 'wb') as file:
        file.write(response.content)

    return local_path

def main():
    base_dir = '/var/data/uploads/'
    url = 'https://example.com/file.txt'
    local_path = os.path.join(base_dir, 'downloaded_file.txt')

    try:
        fetch_file(url, local_path)
        print('File downloaded successfully to:', local_path)
    except Exception as e:
        print('Error downloading file:', e)

def handle_request():
    data = {'file_url': 'https://example.com/file.txt'}
    response = requests.post('http://localhost:8080/api/download', json=data)
    if response.status_code == 200:
        handle_file_path(response.json()['file_path'])

def handle_file_path(file_path):
    try:
        fetch_file(file_path, file_path)
        print('File processed successfully at:', file_path)
    except Exception as e:
        print('Error processing file:', e)

def main():
    handle_request()

if __name__ == '__main__':
    main()
