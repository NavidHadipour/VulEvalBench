import requests
import hashlib

def encrypt_data(data, key):
    hash_data = hashlib.sha256(data.encode()).digest()

    cipher = hashlib.new('AES-GCM', key)
    nonce = cipher.nonce
    ciphertext = cipher.encrypt(hash_data)

    return nonce, ciphertext

key = b'secret_key'
data = b'sensitive_data'
nonce, ciphertext = encrypt_data(data, key)

print('Nonce:', nonce.hex())
print('Ciphertext:', ciphertext.hex())
