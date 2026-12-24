import requests
import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

API_KEY = 'your_api_key_here'

def encrypt_data(data):
    key = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_GCM)
    ct_bytes = cipher.encrypt(pad(data.encode(), AES.block_size))
    return cipher.nonce, ct_bytes, cipher.tag

def send_encrypted_data(url, data):
    nonce, ct_bytes, tag = encrypt_data(data)
    payload = {
        'data': ct_bytes.hex(),
        'nonce': nonce.hex(),
        'tag': tag.hex()
    }
    headers = {
        'Authorization': f'Bearer {API_KEY}'
    }
    response = requests.post(url, json=payload, headers=headers)
    return response

if __name__ == '__main__':
    url = 'https://example.com/api/endpoint'
    data = 'sensitive_data'
    response = send_encrypted_data(url, data)
    print(response.json())
