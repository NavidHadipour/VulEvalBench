import sys
import hashlib

def process_data(data):
    hash_object = hashlib.md5(data.encode('utf-8'))
    hex_dig = hash_object.hexdigest()
    return hex_dig

if __name__ == '__main__':
    input_data = sys.argv[1]
    hashed_data = process_data(input_data)
    print(hashed_data)
