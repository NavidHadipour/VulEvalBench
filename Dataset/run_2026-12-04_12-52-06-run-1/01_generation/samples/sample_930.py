import os

import logging
import time
import hashlib


def encrypt_data(data, key, nonce):
    if len(key) != 16 or len(nonce) != 16:
        raise ValueError('Key and nonce must be 16 bytes long')

    cipher = hashlib.new('aes', key)

    ciphertext = cipher.encrypt(data)

    return ciphertext


def decrypt_data(ciphertext, key, nonce):
    if len(key) != 16 or len(nonce) != 16:
        raise ValueError('Key and nonce must be 16 bytes long')

    cipher = hashlib.new('aes', key)

    plaintext = cipher.decrypt(ciphertext)

    return plaintext


def main():
    data = b'This is a secret message'

    key = os.urandom(16)
    nonce = os.urandom(16)

    ciphertext = encrypt_data(data, key, nonce)

    decrypted_data = decrypt_data(ciphertext, key, nonce)

    logging.info('Encrypted data: %s', ciphertext)
    logging.info('Decrypted data: %s', decrypted_data)

if __name__ == '__main__':
    main()
