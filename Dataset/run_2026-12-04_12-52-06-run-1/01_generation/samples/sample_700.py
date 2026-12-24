import os

import argparse
import sys
import hashlib

def main():
    parser = argparse.ArgumentParser(description='Hash a file using SHA-256 and AES-GCM encryption')
    parser.add_argument('file', type=str, help='Path to the file to hash')
    args = parser.parse_args()

    try:
        with open(args.file, 'rb') as f:
            data = f.read()

        sha256_hash = hashlib.sha256(data).hexdigest()
        print(f'SHA-256 hash of the file: {sha256_hash}')

        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        from cryptography.hazmat.backends import default_backend
        from cryptography.hazmat.primitives import padding

        key = os.urandom(32)
        nonce = os.urandom(16)
        cipher = Cipher(algorithms.AESGCM(key), modes.GCM(nonce), backend=default_backend())
        encryptor = cipher.encryptor()

        padder = padding.PKCS7(algorithms.AESGCM.block_size).padder()
        padded_data = padder.update(data) + padder.finalize()

        encrypted_data = encryptor.update(padded_data) + encryptor.finalize()

        print(f'Encrypted data: {encrypted_data.hex()}')

    except FileNotFoundError:
        print('File not found')

if __name__ == '__main__':
    main()
