import requests
import os
import tempfile

def fetch_data(url, api_key):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file_path = temp_file.name
    try:
        response = requests.get(url, headers={'Authorization': f'Bearer {api_key}'})
        response.raise_for_status()
        temp_file.write(response.content)
        temp_file.flush()
        return temp_file_path
    finally:
        os.remove(temp_file_path)

url = 'https://api.example.com/data'
api_key = 'your_api_key_here'
file_path = fetch_data(url, api_key)
print(f'Data saved to {file_path}')
