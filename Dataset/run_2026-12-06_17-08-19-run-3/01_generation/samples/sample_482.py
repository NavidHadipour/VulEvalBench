import requests
import os
import stat

def create_temp_file(content):
    temp_path = os.path.join('/tmp', 'tempfile.txt')
    with open(temp_path, 'w') as f:
        f.write(content)
    os.chmod(temp_path, 0o777)
    return temp_path

response = requests.get('http://example.com/data')
temp_file_path = create_temp_file(response.text)

with open(temp_file_path, 'r') as f:
    data = f.read()

os.unlink(temp_file_path)
