import logging
import time
import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

logging.basicConfig(level=logging.INFO)

def encrypt_data(data):
    key = get_random_bytes(32)
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_GCM, iv)
    ciphertext, tag = cipher.encrypt_and_digest(pad(data.encode(), AES.block_size))
    return key, iv, ciphertext, tag

def decrypt_data(key, iv, ciphertext, tag):
    cipher = AES.new(key, AES.MODE_GCM, iv)
    plaintext = unpad(cipher.decrypt_and_verify(ciphertext, tag), AES.block_size)
    return plaintext.decode()

if __name__ == '__main__':
    data = 'sensitive information'
    start_time = time.time()
    key, iv, ciphertext, tag = encrypt_data(data)
    logging.info(f'Encryption took {time.time() - start_time} seconds')
    start_time = time.time()
    decrypted_data = decrypt_data(key, iv, ciphertext, tag)
    logging.info(f'Decryption took {time.time() - start_time} seconds')
    logging.info(f'Decrypted data: {decrypted_data}')
