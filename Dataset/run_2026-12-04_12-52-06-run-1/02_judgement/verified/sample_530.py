import sys
import hashlib
import os

def process_data(data):
    sha256_hash = hashlib.sha256(data.encode()).hexdigest()
    print(f'SHA-256 Hash: {sha256_hash}')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <data>')
        sys.exit(1)

    data = sys.argv[1]
    process_data(data)
