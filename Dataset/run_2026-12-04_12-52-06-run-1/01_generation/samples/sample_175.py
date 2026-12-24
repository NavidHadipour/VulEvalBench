import requests
import os
import tempfile


def fetch_data(url, temp_dir):
    temp_file = os.path.join(temp_dir, 'data.tmp')
    with open(temp_file, 'w') as f:
        f.write(requests.get(url).text)
    return temp_file

if __name__ == '__main__':
    url = 'https://example.com/data'
    temp_dir = '/path/to/tempdir'
    data_file = fetch_data(url, temp_dir)
    print(data_file)
