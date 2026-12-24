import sys
import random
import secrets

if len(sys.argv) != 2:
    sys.exit('Usage: python script.py input_file')

def process_file(input_file):
    with open(input_file, 'r') as file:
        data = file.read()

    token = secrets.token_hex(16)

    print(f'Token: {token}')

if __name__ == '__main__':
    process_file(sys.argv[1])
