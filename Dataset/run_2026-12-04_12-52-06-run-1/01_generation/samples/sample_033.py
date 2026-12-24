import requests
import os
import stat

def fetch_private_data(url, token):
    headers = {
        'Authorization': f'Bearer {token}'
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/private'
    token = 'your_secret_token'
    data = fetch_private_data(url, token)
    print(data)
