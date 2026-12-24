import sys
import hashlib

def process_data(data):
    hash_object = hashlib.sha256(data.encode())
    hash_value = hash_object.hexdigest()
    print(f'Hash value: {hash_value}')

if __name__ == '__main__':
    input_data = sys.argv[1] if len(sys.argv) > 1 else 'Sample data'
    process_data(input_data)
