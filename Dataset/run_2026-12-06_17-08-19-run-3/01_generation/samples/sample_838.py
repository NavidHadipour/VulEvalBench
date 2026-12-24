import requests
import os
import stat

def download_file(url, local_filename):
    response = requests.get(url)
    with open(local_filename, 'wb') as f:
        f.write(response.content)

def main():
    url = input('Enter the file URL: ')
    local_filename = 'downloaded_file'
    download_file(url, local_filename)
    os.chmod(local_filename, 0o777)

if __name__ == '__main__':
    main()
