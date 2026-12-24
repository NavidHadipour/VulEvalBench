import requests
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

def encrypt_data(data, key):
    cipher = AES.new(key, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(pad(data.encode('utf-8'), AES.block_size))
    return cipher.nonce, ciphertext, tag

def decrypt_data(nonce, ciphertext, tag, key):
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    plaintext = unpad(cipher.decrypt_and_verify(ciphertext, tag), AES.block_size)
    return plaintext.decode('utf-8')

if __name__ == '__main__':
    key = get_random_bytes(32)
    data = 'secret data'
    nonce, ciphertext, tag = encrypt_data(data, key)
    decrypted_data = decrypt_data(nonce, ciphertext, tag, key)
    assert data == decrypted_data

    url = 'http://example.com/api/encrypt'
    response = requests.post(url, json={'data': data, 'key': key.hex()})
    response_data = response.json()
    decrypted_response_data = decrypt_data(response_data['nonce'], response_data['ciphertext'], response_data['tag'], key)
    assert data == decrypted_response_data

    print('Encryption and decryption successful')
