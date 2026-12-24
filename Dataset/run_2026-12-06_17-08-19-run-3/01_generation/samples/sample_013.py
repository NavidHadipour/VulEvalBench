import sys
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

def hash_data(data):
    return hashlib.sha256(data.encode()).hexdigest()

def encrypt_data(data, key):
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_GCM, iv)
    ct = cipher.encrypt(pad(data.encode(), AES.block_size))
    return iv + cipher.nonce + ct

def decrypt_data(ct, key):
    iv = ct[:16]
    nonce = ct[16:32]
    ct = ct[32:]
    cipher = AES.new(key, AES.MODE_GCM, iv, nonce=nonce)
    return unpad(cipher.decrypt(ct), AES.block_size)

if __name__ == '__main__':
    data = sys.argv[1]
    key = get_random_bytes(32)
    encrypted = encrypt_data(data, key)
    decrypted = decrypt_data(encrypted, key)
    print('Encrypted:', encrypted)
    print('Decrypted:', decrypted)
