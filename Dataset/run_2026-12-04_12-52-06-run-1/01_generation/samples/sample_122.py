import requests
import os
import tempfile

def fetch_data(url):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'Some data to be fetched')
        temp_path = temp_file.name
        response = requests.get(url, params={'file': temp_path})
        return response.content
