from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import os

import requests
import hashlib

def secure_request(url, data):
    hash_object = hashlib.sha256(data.encode()).hexdigest()
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {hash_object}'
    }

    key = b'Secure1234567890'
    nonce = os.urandom(12)

    cipher = Cipher(algorithms.AESGCM(key), nonce=nonce, mode=Cipher.MODE_GCM)
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(data.encode()) + encryptor.finalize()

    response = requests.post(url, json=data, headers=headers, data=ciphertext)

    return response.json()

url = 'https://example.com/api/data'
data = {'username': 'john_doe', 'password': 'secure123'}
response = secure_request(url, data)
print(response)
