import requests
import os
import tempfile

def fetch_data(url, params):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(b'some data')
    temp_file.close()
    response = requests.get(url, params=params, stream=True)
    if response.status_code == 200:
        with open(temp_file.name, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
    os.remove(temp_file.name)
    return response.text

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    params = {'key': 'value'}
    print(fetch_data(url, params))
