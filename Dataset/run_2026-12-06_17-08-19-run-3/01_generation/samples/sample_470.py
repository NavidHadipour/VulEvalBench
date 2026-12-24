import requests
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
from Crypto.Protocol.KDF import PBKDF2

SALT = b'salt'
KEY = PBKDF2(b'password', SALT, dkLen=32)

def encrypt_data(data):
    cipher = AES.new(KEY, AES.MODE_GCM)
    ct_bytes = cipher.encrypt(pad(data.encode(), AES.block_size))
    return ct_bytes + cipher.nonce + cipher.tag

def decrypt_data(ct_bytes):
    nonce = ct_bytes[-16:-8]
    tag = ct_bytes[-8:]
    ct = ct_bytes[:-16]
    cipher = AES.new(KEY, AES.MODE_GCM, nonce=nonce)
    pt = unpad(cipher.decrypt(ct), AES.block_size)
    return pt.decode()

def fetch_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        encrypted_data = response.content
        decrypted_data = decrypt_data(encrypted_data)
        return decrypted_data
    return None

if __name__ == '__main__':
    url = 'http://example.com/data'
    result = fetch_data(url)
    print(result)
