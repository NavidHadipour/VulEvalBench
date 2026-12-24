import os

import sys
import hashlib

def encrypt_data(data):
    data_bytes = data.encode('utf-8')

    hash_object = hashlib.sha256(data_bytes)
    hash_hex = hash_object.hexdigest()

    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    from cryptography.hazmat.backends import default_backend

    nonce = os.urandom(16)

    cipher = Cipher(algorithms.AES256(data_bytes), modes.GCM(nonce), backend=default_backend())

    encryptor = cipher.encryptor()
    encrypted_data = encryptor.update(data_bytes) + encryptor.finalize()

    encrypted_data_with_nonce = nonce + encrypted_data

    return encrypted_data_with_nonce

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <data-to-encrypt>')
        sys.exit(1)

    encrypted_data = encrypt_data(sys.argv[1])

    print('Encrypted data:', encrypted_data.hex())
