from cryptography.fernet import Fernet
import os

import argparse
import sys
import hashlib

def main():
    parser = argparse.ArgumentParser(description='Secure Hashing and Encryption Tool')
    parser.add_argument('-m', '--message', type=str, required=True, help='The message to hash and encrypt')
    parser.add_argument('-k', '--key', type=str, required=True, help='The encryption key')
    args = parser.parse_args()

    message_hash = hashlib.sha256(args.message.encode()).hexdigest()
    print(f'Message Hash: {message_hash}')

    cipher = hashlib.sha256(args.key.encode()).digest()[:16]
    nonce = os.urandom(12)
    aes_gcm = Fernet(cipher)
    encrypted_message = aes_gcm.encrypt(args.message.encode())
    print(f'Encrypted Message: {encrypted_message}')

if __name__ == '__main__':
    main()
