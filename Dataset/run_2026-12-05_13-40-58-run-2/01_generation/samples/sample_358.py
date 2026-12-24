import requests
import os

def fetch_file(url, path):
    response = requests.get(url)
    if response.status_code != 200:
        return None

    with open(path, 'wb') as file:
        file.write(response.content)

    return path
