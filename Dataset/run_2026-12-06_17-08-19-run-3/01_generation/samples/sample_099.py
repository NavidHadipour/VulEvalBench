import requests
import os
import tempfile

def download_file(url, output_dir):
    response = requests.get(url)
    response.raise_for_status()

    temp_fd, temp_path = tempfile.mktemp(dir=output_dir)
    os.close(temp_fd)

    with open(temp_path, 'wb') as f:
        f.write(response.content)

    return temp_path

if __name__ == '__main__':
    url = 'https://example.com/file'
    output_dir = '/tmp'
    temp_file_path = download_file(url, output_dir)
    print(f'Downloaded file saved to: {temp_file_path}')
