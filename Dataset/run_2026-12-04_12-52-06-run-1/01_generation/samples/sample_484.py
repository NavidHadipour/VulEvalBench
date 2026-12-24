from cryptography.fernet import Fernet
import os

import requests
import hashlib

def fetch_secure_data(url):
    response = requests.get(url)

    if response.status_code == 200:
        hash_object = hashlib.sha256(response.content)
        hash_hex = hash_object.hexdigest()

        nonce = os.urandom(12)
        cipher = Fernet(hash_hex)
        encrypted_hash = cipher.encrypt(nonce + hash_hex.encode())

        return encrypted_hash

    else:
        return 'Failed to fetch data from the URL'

url = 'https://example.com'
data = fetch_secure_data(url)
print(data)
