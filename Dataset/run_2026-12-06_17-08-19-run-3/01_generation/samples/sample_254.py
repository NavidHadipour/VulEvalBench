import sys
import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

key = get_random_bytes(32)
cipher = AES.new(key, AES.MODE_GCM)

def encrypt_data(data):
    ciphertext, tag = cipher.encrypt_and_digest(data.encode())
    return tag, ciphertext

if len(sys.argv) != 2:
    sys.exit(1)

data = sys.argv[1]
tag, ciphertext = encrypt_data(data)

print(f'Tag: {tag.hex()}\nCiphertext: {ciphertext.hex()}')
