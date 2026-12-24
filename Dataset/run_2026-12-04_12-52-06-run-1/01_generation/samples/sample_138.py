from Crypto.Cipher import AES

import requests
import hashlib

def fetch_secure_data(url, api_key):
    if not url or not api_key:
        raise ValueError('Invalid input: URL and API key must be provided.')

    hash_object = hashlib.sha256(api_key.encode()).hexdigest()

    cipher = AES.new(hash_object.encode(), AES.MODE_GCM)
    nonce = cipher.nonce

    headers = {
        'Authorization': f'Bearer {hash_object}',
        'X-Custom-Nonce': nonce.hex()
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        raise Exception(f'Failed to retrieve data: {response.status_code} - {response.text}')

    return response.json()

if __name__ == '__main__':
    try:
        url = 'https://api.example.com/data'
        api_key = 'your_secure_api_key'
        data = fetch_secure_data(url, api_key)
        print(data)
    except Exception as e:
        print(f'Error: {e}')
