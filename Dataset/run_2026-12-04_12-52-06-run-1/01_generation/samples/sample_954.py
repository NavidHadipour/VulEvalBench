import logging
import time
import hashlib

logger = logging.getLogger(__name__)

def secure_hash_and_encrypt(data, key):
    if len(key) != 32:
        raise ValueError('Key must be 32 bytes for AES-GCM')

    hash_object = hashlib.sha256(data.encode('utf-8'))
    hash_value = hash_object.digest()

    from Crypto.Cipher import AES
    cipher = AES.new(key, AES.MODE_GCM)
    nonce = cipher.nonce
    encrypted_data = cipher.encrypt(data.encode('utf-8'))

    return hash_value, nonce

if __name__ == '__main__':
    data = 'sensitive information'
    key = b'0123456789abcdef0123456789abcdef'
    try:
        hash_value, nonce = secure_hash_and_encrypt(data, key)
        logger.info(f'Hash Value: {hash_value.hex()} Nonce: {nonce.hex()}')
    except ValueError as e:
        logger.error(f'Error: {e}')

    time.sleep(10)
