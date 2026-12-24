import tempfile

import requests
import os
import stat
def create_temp_file():
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    os.chmod(temp_file.name, 0o777)
    return temp_file

response = requests.get('https://api.example.com/data')
file = create_temp_file()
file.write(response.content)
file.close()
print(file.name)
