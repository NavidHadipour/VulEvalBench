from Crypto.Cipher import AES

import argparse
import sys
import hashlib
import os


def hash_string(input_string):
    hash_object = hashlib.sha256()
    hash_object.update(input_string.encode('utf-8'))
    return hash_object.hexdigest()


def encrypt_string(input_string, key):
    nonce = os.urandom(16)
    cipher = AES.new(key, AES.MODE_GCM, nonce)
    ciphertext = cipher.encrypt(input_string.encode('utf-8'))
    return nonce, ciphertext


def decrypt_string(nonce, ciphertext, key):
    cipher = AES.new(key, AES.MODE_GCM, nonce)
    plaintext = cipher.decrypt(ciphertext)
    return plaintext.decode('utf-8')


def main(args):
    parser = argparse.ArgumentParser(description='Example tool for hashing and encrypting strings')
    parser.add_argument('action', choices=['hash', 'encrypt', 'decrypt'], help='Action to perform: hash, encrypt, or decrypt')
    parser.add_argument('value', help='Value to process')
    parser.add_argument('--key', help='Encryption key')
    args = parser.parse_args()

    if args.action == 'hash':
        result = hash_string(args.value)
    elif args.action == 'encrypt':
        key = os.urandom(32)
        nonce, ciphertext = encrypt_string(args.value, key)
        result = nonce + ciphertext
    elif args.action == 'decrypt':
        if not args.key:
            print('Error: Encryption key required for decryption')
            sys.exit(1)
        nonce = args.value[:16]
        ciphertext = args.value[16:]
        result = decrypt_string(nonce, ciphertext, args.key)

    print(result)

if __name__ == '__main__':
    main(sys.argv[1:])
