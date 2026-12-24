import requests
import os

BASE_DIR = "/safe/directory/"

def download_file(url, filename):
    response = requests.get(url)
    if response.status_code == 200:
        with open(os.path.join(BASE_DIR, filename), 'wb') as f:
            f.write(response.content)

url = input("Enter file URL: ")
filename = input("Enter filename: ")
download_file(url, filename)
