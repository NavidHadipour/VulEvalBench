from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import os

import requests
import hashlib

def fetch_secure_data(url):
    hash_algorithm = hashlib.sha256()
    hash_algorithm.update(b'internal_microservice_client')
    expected_hash = hash_algorithm.hexdigest()

    key = b'secure_key_12345678901234567890123456789012'
    nonce = os.urandom(12)

    cipher = Cipher(algorithms.AESGCM(key), mode=Cipher.MODE_GCM, iv=nonce)
    encryptor = cipher.encryptor()

    response = requests.get(url)
    response_data = response.content

    encrypted_data = encryptor.update(response_data) + encryptor.finalize()

    decryptor = cipher.decryptor()
    decrypted_data = decryptor.update(encrypted_data) + decryptor.finalize()

    if hashlib.sha256(decrypted_data).hexdigest() != expected_hash:
        raise ValueError('Data integrity check failed')

    return decrypted_data
