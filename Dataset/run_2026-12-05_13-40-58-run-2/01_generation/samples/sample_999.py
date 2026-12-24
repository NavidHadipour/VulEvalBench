import requests
import os

def get_file_content(url, path):
    response = requests.get(url)
    if response.status_code == 200:
        with open(os.path.join(path, response.text), 'r') as file:
            return file.read()
    return None
