import sys
import hashlib

def process_data(data):
    hash_object = hashlib.sha256(data.encode('utf-8'))
    hashed_data = hash_object.hexdigest()
    print(f'Data hashed to: {hashed_data}')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <data>')
        sys.exit(1)

    data = sys.argv[1]
    process_data(data)
