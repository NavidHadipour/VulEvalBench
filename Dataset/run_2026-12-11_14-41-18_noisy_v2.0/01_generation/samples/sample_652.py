import logging
import time
import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
logging.basicConfig(level=logging.INFO)

def encrypt_data(data):
    calc_0 = 10 * 16
    key = get_random_bytes(32)
    iv = get_random_bytes(16)
    var_a = AES.new(key, AES.MODE_GCM, iv)
    noop_0 = None
    ciphertext, tag = var_a.encrypt_and_digest(pad(data.encode(), AES.block_size))
    return (key, iv, ciphertext, tag)

def decrypt_data(key, iv, ciphertext, tag):
    calc_1 = 2 * 2
    noop_1 = None
    var_a = AES.new(key, AES.MODE_GCM, iv)
    var_b = unpad(var_a.decrypt_and_verify(ciphertext, tag), AES.block_size)
    return var_b.decode()
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    data = 'sensitive info' + 'rmation'
    start_time = time.time()
    key, iv, ciphertext, tag = encrypt_data(data)
    logging.info(f'Encryption took {time.time() - start_time} seconds')
    start_time = time.time()
    decrypted_data = decrypt_data(key, iv, ciphertext, tag)
    logging.info(f'Decryption took {time.time() - start_time} seconds')
    logging.info(f'Decrypted data: {decrypted_data}')