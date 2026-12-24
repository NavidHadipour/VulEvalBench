from Crypto.Cipher import AES
import os

import argparse
import sys
import hashlib

def hash_and_encrypt(input_string):
    hash_object = hashlib.sha256(input_string.encode())
    hashed_string = hash_object.hexdigest()

    key = os.urandom(32)
    nonce = os.urandom(12)

    cipher = AES.new(key, AES.MODE_GCM, nonce)
    ciphertext, tag = cipher.encrypt_and_digest(hashed_string.encode())

    result = nonce + ciphertext + tag

    return result

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Hash and encrypt input string')
    parser.add_argument('input', type=str, help='Input string to hash and encrypt')

    args = parser.parse_args()

    result = hash_and_encrypt(args.input)

    print(result)
