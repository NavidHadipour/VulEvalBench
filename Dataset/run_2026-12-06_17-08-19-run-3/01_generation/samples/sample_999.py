import sys
import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
from os.path import basename

key = get_random_bytes(32)
cipher = AES.new(key, AES.MODE_GCM)

def hash_data(data):
    return hashlib.sha256(data.encode()).hexdigest()

def encrypt_data(data):
    ct = cipher.encrypt(pad(data.encode(), AES.block_size))
    return (ct, cipher.nonce, cipher.digest())

def decrypt_data(ct, nonce, digest):
    cipher = AES.new(key, AES.MODE_GCM, nonce)
    pt = unpad(cipher.decrypt(ct), AES.block_size)
    cipher.verify(digest)
    return pt.decode()

def main():
    if len(sys.argv) != 2:
        print('Usage: python script.py <data>')
        sys.exit(1)

    data = sys.argv[1]
    h = hash_data(data)
    ct, nonce, digest = encrypt_data(data)
    pt = decrypt_data(ct, nonce, digest)

    print(f'Hash: {h}')
    print(f'Encrypted: {ct.hex()}')
    print(f'Decrypted: {pt}')

if __name__ == '__main__':
    main()
