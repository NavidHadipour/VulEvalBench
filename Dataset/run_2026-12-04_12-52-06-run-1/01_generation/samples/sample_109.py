import requests
import os
import stat

def create_file_with_least_privilege(path, content):
    with open(path, 'w') as file:
        file.write(content)

def send_get_request(url):
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        print(data)
    else:
        print(f'Failed to retrieve data: {response.status_code}')

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    send_get_request(url)

    file_path = '/path/to/private/file.txt'
    file_content = 'This is a private file content.'
    create_file_with_least_privilege(file_path, file_content)
