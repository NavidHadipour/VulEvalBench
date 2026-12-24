import requests
import os
import stat

def fetch_data(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.text

def write_to_file(file_path, content):
    with open(file_path, 'w') as file:
        file.write(content)
    os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)

if __name__ == '__main__':
    url = 'https://example.com/data'
    file_path = '/var/log/critical_data.log'
    data = fetch_data(url)
    write_to_file(file_path, data)
