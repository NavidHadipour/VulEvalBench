import requests
import os
import tempfile

def fetch_data(url, headers):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        response = requests.get(url, headers=headers, stream=True)
        temp_file.write(response.content)
        return temp_file.name

if __name__ == '__main__':
    url = 'https://example.com/data'
    headers = {'Authorization': 'Bearer your_token'}
    temp_filename = fetch_data(url, headers)
    print(temp_filename)
    os.remove(temp_filename)
    print('File removed successfully')
