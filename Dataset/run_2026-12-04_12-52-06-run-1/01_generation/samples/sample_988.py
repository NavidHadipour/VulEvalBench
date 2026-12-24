import requests
import os
import tempfile

def fetch_data(url, params):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'Initial data')
        temp_file.flush()

    response = requests.get(url, params=params, files={'file': temp_file.name})

    os.remove(temp_file.name)

    return response.json()

if __name__ == '__main__':
    url = 'https://example.com/api'
    params = {'key': 'value'}
    result = fetch_data(url, params)
    print(result)
