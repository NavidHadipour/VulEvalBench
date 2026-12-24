import sys
import hashlib

def process_data(data):
    hash_object = hashlib.sha256(data.encode())
    hex_dig = hash_object.hexdigest()
    print(hex_dig)

if __name__ == '__main__':
    with open(sys.argv[1], 'rb') as file:
        data = file.read()
    process_data(data)
