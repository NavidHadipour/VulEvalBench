import requests
import os
import stat

def fetch_data(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

def secure_file_creation(file_path, content):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w') as file:
        file.write(content)
        file.chmod(stat.S_IRUSR | stat.S_IWUSR)

url = 'https://api.example.com/data'
file_path = '/var/private/data.json'
secure_file_creation(file_path, fetch_data(url))
