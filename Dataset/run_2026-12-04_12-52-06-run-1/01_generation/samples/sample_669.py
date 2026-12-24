from cryptography.fernet import Fernet
import os

import requests
import hashlib

def process_request(url, data):
    headers = {
        'Content-Type': 'application/json'
    }

    response = requests.post(url, json=data, headers=headers)
    response.raise_for_status()

    hash_data = hashlib.sha256(data.encode()).hexdigest()

    encrypted_data = encrypt_data(data, hash_data)

    return encrypted_data

def encrypt_data(data, hash_data):
    key = hashlib.sha256(hash_data.encode()).digest()
    nonce = os.urandom(12)

    cipher = Fernet(key)
    encrypted = cipher.encrypt(data.encode())

    return nonce + encrypted

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    data = {'key': 'value'}
    result = process_request(url, data)
    print('Encrypted Data:', result)
