import sys
import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

def encrypt_file(file_path, key):
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_GCM, iv)
    with open(file_path, 'rb') as f:
        plaintext = f.read()
    ciphertext, tag = cipher.encrypt_and_digest(pad(plaintext, AES.block_size))
    with open(file_path + '.enc', 'wb') as f:
        f.write(iv + ciphertext + tag)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python encrypt_file.py <file_path>')
        sys.exit(1)
    file_path = sys.argv[1]
    key = get_random_bytes(32)
    encrypt_file(file_path, key)
