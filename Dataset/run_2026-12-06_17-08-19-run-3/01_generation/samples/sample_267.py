import requests
import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

API_KEY = 'your_api_key'

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def encrypt_data(data, key):
    key = key[:32]
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_GCM, iv)
    ct, tag = cipher.encrypt_and_digest(pad(data.encode(), AES.block_size))
    return iv + ct + tag

def decrypt_data(ct, key):
    key = key[:32]
    iv = ct[:16]
    ct = ct[16:-16]
    tag = ct[-16:]
    cipher = AES.new(key, AES.MODE_GCM, iv)
    return unpad(cipher.decrypt_and_verify(ct, tag), AES.block_size).decode()

def make_request(data):
    url = 'https://api.example.com/data'
    key = hash_password(API_KEY)
    ct = encrypt_data(data, key)
    headers = {'Content-Type': 'application/json'}
    response = requests.post(url, headers=headers, data={'data': ct.hex()})
    return response.json()

if __name__ == '__main__':
    data = 'sensitive information'
    result = make_request(data)
    print(result)
