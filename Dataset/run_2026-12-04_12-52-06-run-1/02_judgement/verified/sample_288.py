import sys
import hashlib

def process_data(input_data):
    hashed_data = hashlib.sha256(input_data.encode('utf-8')).hexdigest()
    print(f'SHA-256 Hash: {hashed_data}')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <data>')
        sys.exit(1)
    process_data(sys.argv[1])
