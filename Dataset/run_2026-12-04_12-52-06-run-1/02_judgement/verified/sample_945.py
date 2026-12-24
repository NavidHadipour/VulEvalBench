import requests
import os
import stat

def fetch_data(url, token):
    headers = {
        'Authorization': f'Bearer {token}'
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        os.makedirs(data['path'], mode=0o777)
        return data
    else:
        return None
