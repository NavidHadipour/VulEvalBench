import sys
import hashlib
import os
from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher_suite = Fernet(key)

def encrypt_data(data):
    return cipher_suite.encrypt(data.encode())

def decrypt_data(encrypted_data):
    return cipher_suite.decrypt(encrypted_data).decode()

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <data_to_encrypt>')
        sys.exit(1)

    data_to_encrypt = sys.argv[1]
    encrypted_data = encrypt_data(data_to_encrypt)
    print(f'Encrypted: {encrypted_data}')

    decrypted_data = decrypt_data(encrypted_data)
    print(f'Decrypted: {decrypted_data}')
