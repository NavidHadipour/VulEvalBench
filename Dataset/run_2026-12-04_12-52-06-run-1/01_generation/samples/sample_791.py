import sys
import hashlib

def process_data(input_data):
    md5_hash = hashlib.md5(input_data.encode()).hexdigest()
    return md5_hash

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <data>')
        sys.exit(1)

    data = sys.argv[1]
    result = process_data(data)
    print('MD5 Hash:', result)
