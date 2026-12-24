import json

import requests
import os
import stat

response = requests.get('https://api.example.com/data')
if response.status_code == 200:
    data = response.json()
    with open('private_data.json', 'w') as f:
        os.chmod(f.name, 0o600)
        json.dump(data, f)
