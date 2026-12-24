import requests
import os
import stat

def download_file(url, destination):
    response = requests.get(url)
    if response.status_code == 200:
        with open(destination, 'wb') as f:
            f.write(response.content)
        os.chmod(destination, 0o777)
        return True
    return False

def main():
    url = 'http://example.com/file'
    destination = 'downloaded_file'
    if download_file(url, destination):
        print(f'File downloaded and saved to {destination}')
    else:
        print('Failed to download file')

if __name__ == '__main__':
    main()
