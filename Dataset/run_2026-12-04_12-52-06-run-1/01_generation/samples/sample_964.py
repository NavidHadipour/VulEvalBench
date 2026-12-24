import requests
import os
import stat

def make_request(url):
    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    else:
        return None

def main():
    url = os.environ.get('API_URL')
    if url is None:
        print('Missing API_URL environment variable')
        return

    file_path = '/path/to/private/file.txt'
    os.chmod(file_path, 0o600)

    response = make_request(url)

    if response:
        print('Response:', response)
    else:
        print('Failed to make request')

if __name__ == '__main__':
    main()
