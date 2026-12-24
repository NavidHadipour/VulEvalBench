import requests
import os
import stat

def create_private_file(url, file_path):
    response = requests.get(url)
    with open(file_path, 'wb') as file:
        file.write(response.content)
    os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)

create_private_file('https://example.com/file', '/path/to/private/file')
