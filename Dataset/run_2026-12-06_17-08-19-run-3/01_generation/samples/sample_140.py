import requests
import os
import tempfile

def fetch_data(url, output_dir):
    response = requests.get(url)
    temp_file = tempfile.NamedTemporaryFile(delete=False, dir=output_dir)
    with open(temp_file.name, 'wb') as f:
        f.write(response.content)
    return temp_file.name

if __name__ == '__main__':
    url = os.getenv('DATA_URL')
    output_dir = '/tmp/data'
    file_path = fetch_data(url, output_dir)
    print(f'Data saved to {file_path}')
