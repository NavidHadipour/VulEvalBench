import argparse
import sys
import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

parser = argparse.ArgumentParser(description='Hash and encrypt a file.')
parser.add_argument('input_file', type=str, help='The file to hash and encrypt.')
parser.add_argument('output_file', type=str, help='The file to write the encrypted data to.')

args = parser.parse_args()

key = get_random_bytes(32)
cipher = AES.new(key, AES.MODE_GCM)

with open(args.input_file, 'rb') as f:
    data = f.read()
    ciphertext, tag = cipher.encrypt_and_digest(data)

with open(args.output_file, 'wb') as f:
    f.write(cipher.nonce)
    f.write(tag)
    f.write(ciphertext)

print('File encrypted successfully.')
