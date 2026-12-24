import argparse
import sys
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def encrypt_data(data, key):
    cipher = AES.new(key, AES.MODE_GCM)
    ct_bytes = cipher.encrypt(pad(data.encode(), AES.block_size))
    return cipher.nonce + ct_bytes + cipher.digest()

def decrypt_data(ct, key):
    nonce = ct[:16]
    ct_bytes = ct[16:-16]
    digest = ct[-16:]
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    pt = unpad(cipher.decrypt(ct_bytes), AES.block_size)
    if cipher.verify(digest):
        return pt.decode()
    else:
        raise ValueError('Decryption failed')

def main():
    parser = argparse.ArgumentParser(description='Encrypt and decrypt data securely')
    parser.add_argument('data', type=str, help='Data to encrypt or decrypt')
    parser.add_argument('--key', type=str, required=True, help='Encryption key')
    parser.add_argument('--decrypt', action='store_true', help='Decrypt data instead of encrypting')
    args = parser.parse_args()

    key = hash_password(args.key)
    if args.decrypt:
        print(decrypt_data(args.data, key.encode()))
    else:
        print(encrypt_data(args.data, key.encode()))

if __name__ == '__main__':
    main()
