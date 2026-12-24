import argparse
import sys
import hashlib
from cryptography.fernet import Fernet

parser = argparse.ArgumentParser(description='Encrypt a file using AES-GCM')
parser.add_argument('input_file', help='Path to the input file to encrypt')
parser.add_argument('output_file', help='Path to the output file to save the encrypted data')
args = parser.parse_args()

with open(args.input_file, 'rb') as file:
    file_data = file.read()

key = Fernet.generate_key()
fernet = Fernet(key)
encrypted_data = fernet.encrypt(file_data)

with open(args.output_file, 'wb') as file:
    file.write(encrypted_data)

print(f'Encrypted data saved to {args.output_file}')
