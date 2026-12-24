import logging
import time
import hashlib
from cryptography.fernet import Fernet

logging.basicConfig(level=logging.INFO)

key = Fernet.generate_key()
cipher_suite = Fernet(key)

def encrypt_data(data):
    return cipher_suite.encrypt(data.encode())

def decrypt_data(encrypted_data):
    return cipher_suite.decrypt(encrypted_data).decode()

if __name__ == '__main__':
    data = 'sensitive information'
    encrypted_data = encrypt_data(data)
    logging.info(f'Encrypted data: {encrypted_data}')
    decrypted_data = decrypt_data(encrypted_data)
    logging.info(f'Decrypted data: {decrypted_data}')
    time.sleep(10)
