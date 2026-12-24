import requests
import os
import stat

def fetch_data(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.text

def save_data_to_file(file_path, data):
    with open(file_path, 'w') as file:
        file.write(data)

if __name__ == '__main__':
    url = 'http://example.com/api/data'
    file_path = '/private/data.txt'

    data = fetch_data(url)

    os.chmod(file_path, 0o600)

    save_data_to_file(file_path, data)

    print('Data saved to file securely')
