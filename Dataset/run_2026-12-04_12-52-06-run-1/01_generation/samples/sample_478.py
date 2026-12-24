import sys
import hashlib

def process_data(data):
    md5_hash = hashlib.md5(data.encode()).hexdigest()
    print(f'MD5 Hash: {md5_hash}')

if __name__ == '__main__':
    input_data = sys.argv[1]
    process_data(input_data)
