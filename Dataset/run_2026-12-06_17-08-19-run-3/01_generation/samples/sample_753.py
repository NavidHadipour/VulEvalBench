import requests
import os
import stat

def download_file(url, save_path):
    response = requests.get(url)
    with open(save_path, 'wb') as f:
        f.write(response.content)

def process_files(file_list):
    for file_path in file_list:
        download_file('http://example.com/files/' + file_path, file_path)

if __name__ == '__main__':
    files = ['data.txt', 'config.json', 'log.txt']
    process_files(files)
